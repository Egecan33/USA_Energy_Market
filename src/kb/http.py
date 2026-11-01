"""HTTP access with retries, a consistent user agent and per-host politeness."""

from __future__ import annotations

import threading
import time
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

_host_lock = threading.Lock()
_host_next_slot: dict[str, float] = {}


def _is_retryable(error: BaseException) -> bool:
    if isinstance(error, httpx.HTTPStatusError):
        return error.response.status_code in RETRYABLE_STATUS
    return isinstance(error, httpx.TransportError)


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
