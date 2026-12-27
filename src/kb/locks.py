"""Exclusive locks that the system drops when their holder exits, on Unix and on Windows.

Unix locks the open file or directory with `flock`. Windows cannot open a directory and its
byte locks also block reads, so there the lock is one byte far past the end of any real file.
"""

from __future__ import annotations

import os
import time
from pathlib import Path
from typing import IO

try:
    import fcntl
except ImportError:  # Windows
    fcntl = None
    import msvcrt

LOCK_OFFSET = 0x7FFF0000


def lock(target: int | IO, blocking: bool = True) -> None:
    """Take the exclusive lock on an open file; without `blocking`, raise BlockingIOError."""
    fd = target if isinstance(target, int) else target.fileno()
    if fcntl is not None:
        fcntl.flock(fd, fcntl.LOCK_EX | (0 if blocking else fcntl.LOCK_NB))
        return
    position = os.lseek(fd, 0, os.SEEK_CUR)
    try:
        while True:
            os.lseek(fd, LOCK_OFFSET, os.SEEK_SET)
            try:
                msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
                return
            except OSError:
                if not blocking:
                    raise BlockingIOError("another process holds the lock") from None
                time.sleep(0.05)
    finally:
        os.lseek(fd, position, os.SEEK_SET)


def open_directory(directory: Path) -> int:
    """A descriptor to `lock` on behalf of a directory. The caller closes it."""
    if fcntl is not None:
        return os.open(directory, os.O_RDONLY)
    beside = directory.with_name(f".{directory.name}.lock")  # inside it would look like content
    return os.open(beside, os.O_RDWR | os.O_CREAT)


def windows_process_alive(pid: int) -> bool:
    """Whether a Windows process still runs; a process that cannot be opened counts as alive."""
    import ctypes

    kernel = ctypes.windll.kernel32
    handle = kernel.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not handle:
        return kernel.GetLastError() == 5  # access denied: it exists, under another user
    code = ctypes.c_ulong()
    kernel.GetExitCodeProcess(handle, ctypes.byref(code))
    kernel.CloseHandle(handle)
    return code.value == 259  # STILL_ACTIVE
