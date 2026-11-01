"""HTTP access with retries, a consistent user agent and per-host politeness."""

from __future__ import annotations

import threading
import time
from collections.abc import Iterator
from contextlib import closing, contextmanager
from urllib.parse import urlparse

import httpx
from tenacity import (
    retry,
    retry_if_exception,
    stop_after_attempt,
    wait_exponential_jitter,
)

from kb.config import USER_AGENT

RETRYABLE_STATUS = {408, 425, 429, 500, 502, 503, 504}
DEFAULT_TIMEOUT = httpx.Timeout(30.0, connect=15.0)
MIN_HOST_INTERVAL_SEC = 0.5
MAX_TEXT_SEC = 300

_host_lock = threading.Lock()
_host_next_slot: dict[str, float] = {}


def _is_retryable(error: BaseException) -> bool:
    if isinstance(error, httpx.HTTPStatusError):
        return error.response.status_code in RETRYABLE_STATUS
    return isinstance(error, httpx.TransportError)


def is_transient(error: BaseException) -> bool:
    """True when a failed request says nothing about the resource and may work later."""
    return _is_retryable(error)


def _wait_for_host(url: str) -> None:
    """Space out requests to one host across threads."""
    host = urlparse(url).netloc
    with _host_lock:
        now = time.monotonic()
        slot = max(_host_next_slot.get(host, now), now)
        _host_next_slot[host] = slot + MIN_HOST_INTERVAL_SEC
    if slot > now:
        time.sleep(slot - now)


def make_client(timeout: httpx.Timeout = DEFAULT_TIMEOUT) -> httpx.Client:
    return httpx.Client(
        headers={"User-Agent": USER_AGENT, "Accept": "*/*"},
        follow_redirects=True,
        timeout=timeout,
    )


@retry(
    retry=retry_if_exception(_is_retryable),
    stop=stop_after_attempt(4),
    wait=wait_exponential_jitter(initial=1, max=20),
    reraise=True,
)
def get(client: httpx.Client, url: str, **kwargs) -> httpx.Response:
    """GET `url`, raising for error statuses. 304 is returned, not raised."""
    _wait_for_host(url)
    response = client.get(url, **kwargs)
    if response.status_code != 304:
        response.raise_for_status()
    return response


@contextmanager
def _open(client: httpx.Client, url: str, **kwargs) -> Iterator[httpx.Response]:
    """Open a streaming GET, whatever its status.

    Redirects are followed here because httpx would read each redirect's body itself, unbounded.
    """
    _wait_for_host(url)
    request = client.build_request("GET", url, **kwargs)
    for _ in range(client.max_redirects + 1):
        with closing(client.send(request, stream=True, follow_redirects=False)) as response:
            if response.next_request is None:
                yield response
                return
            request = response.next_request
    raise httpx.TooManyRedirects(f"more than {client.max_redirects} redirects", request=request)


@contextmanager
def stream(client: httpx.Client, url: str, **kwargs) -> Iterator[httpx.Response]:
    """Open a streaming GET for large bodies, raising for error statuses. Not retried.

    Read a body from an untrusted host through `iter_bounded`, or as raw bytes.
    """
    with _open(client, url, **kwargs) as response:
        response.raise_for_status()
        yield response


def iter_bounded(response: httpx.Response, max_bytes: int, deadline: float) -> Iterator[bytes]:
    """Yield a streaming response's body, decompressed, under the limits of an untrusted host.

    `deadline` is a `time.monotonic()` value. The read timeout cannot stop a host that keeps
    sending, because it only limits the gap between bytes. A body past `max_bytes`, decompressed,
    or still arriving at `deadline` raises ValueError.
    """
    # One layer of compression can only overshoot the limit by one chunk's worth, but each extra
    # layer multiplies that within a single chunk, before the limit is ever checked.
    if "," in response.headers.get("content-encoding", ""):
        raise ValueError("refusing stacked content encodings")
    size = 0
    # No chunk size, because waiting to fill one would keep a slow host from reaching these checks.
    for chunk in response.iter_bytes():
        size += len(chunk)
        if size > max_bytes:
            raise ValueError(f"body exceeds {max_bytes} bytes")
        if time.monotonic() > deadline:
            raise ValueError("body still arriving at the deadline")
        yield chunk


@retry(
    retry=retry_if_exception(_is_retryable),
    stop=stop_after_attempt(4),
    wait=wait_exponential_jitter(initial=1, max=20),
    reraise=True,
)
def get_bounded(
    client: httpx.Client, url: str, max_bytes: int, deadline: float, **kwargs
) -> tuple[httpx.Response, bytes]:
    """GET `url` from an untrusted host as `get` does, returning the response and its body.

    The body is read through `iter_bounded`, whose ValueError is not retried.
    """
    with _open(client, url, **kwargs) as response:
        if response.status_code != 304:
            response.raise_for_status()
        return response, b"".join(iter_bounded(response, max_bytes, deadline))


def get_text(client: httpx.Client, url: str, max_bytes: int) -> str:
    """GET text from an untrusted URL through `get_bounded`, with `MAX_TEXT_SEC` to arrive."""
    deadline = time.monotonic() + MAX_TEXT_SEC
    response, body = get_bounded(client, url, max_bytes, deadline)
    return body.decode(response.encoding or "utf-8", errors="replace")
