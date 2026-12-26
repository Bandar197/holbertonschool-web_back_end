#!/usr/bin/env python3
"""Paginate the rows of the popular baby names CSV file."""

import csv
import math
from typing import Dict, List, Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the inclusive start and exclusive end of a page."""
    start = (page - 1) * page_size
    return start, start + page_size


class Server:
    """Serve pages from a cached dataset of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Start with an empty cache and load the file on first use."""
        self.__dataset = None

    def dataset(self) -> List[List]:
        """Return cached data rows, excluding the CSV header."""
        if self.__dataset is None:
            with open(self.DATA_FILE, encoding="utf-8", newline="") as source:
                reader = csv.reader(source)
                next(reader, None)
                self.__dataset = list(reader)
        return self.__dataset

    def get_page(self, page: int = 1, page_size: int = 10) -> List[List]:
        """Return one page or an empty list beyond the last page."""
        assert type(page) is int and page > 0
        assert type(page_size) is int and page_size > 0
        start, end = index_range(page, page_size)
        return self.dataset()[start:end]

    def get_hyper(self, page: int = 1, page_size: int = 10) -> Dict:
        """Return the current page and metadata for page navigation."""
        data = self.get_page(page, page_size)
        total_pages = math.ceil(len(self.dataset()) / page_size)
        return {
            "page_size": len(data),
            "page": page,
            "data": data,
            "next_page": page + 1 if page < total_pages else None,
            "prev_page": page - 1 if page > 1 else None,
            "total_pages": total_pages,
        }
