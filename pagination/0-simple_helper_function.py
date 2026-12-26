#!/usr/bin/env python3
"""Convert a one-based page number into Python slice boundaries."""

from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the inclusive start and exclusive end of a page."""
    start = (page - 1) * page_size
    return start, start + page_size
