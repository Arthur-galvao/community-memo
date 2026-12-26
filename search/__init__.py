"""Offline-first hybrid search package for the community-memo collection."""
from __future__ import annotations

__version__ = "1.0.0"

from .service import MemoIndex

__all__ = ["MemoIndex", "__version__"]
