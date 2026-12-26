"""One sync at a time, across processes. The OS drops the lock if the holder dies."""
from __future__ import annotations

import os
import time
from contextlib import contextmanager
from pathlib import Path


def _try_lock(fd: int) -> bool:
    try:
        if os.name == "nt":
            import msvcrt

            os.lseek(fd, 0, os.SEEK_SET)
            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except OSError:
        return False


@contextmanager
def sync_lock(db_path, wait_s: float = 0.0):
    """Yield True when the lock was taken, False when another sync still holds it."""
    path = Path(str(db_path) + ".lock")
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(str(path), os.O_RDWR | os.O_CREAT)
    try:
        deadline = time.monotonic() + wait_s
        got = _try_lock(fd)
        while not got and time.monotonic() < deadline:
            time.sleep(0.2)
            got = _try_lock(fd)
        yield got
    finally:
        os.close(fd)  # closing releases the lock
