#!/usr/bin/env python3
"""Paginate by stable row indices even when rows have been deleted."""

import csv
from typing import Dict, List, Optional


class Server:
    """Serve pages from a cached dataset of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Start with an empty cache and load the file on first use."""
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Return cached data rows, excluding the CSV header."""
        if self.__dataset is None:
            with open(self.DATA_FILE, encoding="utf-8", newline="") as source:
                reader = csv.reader(source)
                next(reader, None)
                self.__dataset = list(reader)
        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Map original zero-based positions to the remaining rows."""
        if self.__indexed_dataset is None:
            self.__indexed_dataset = dict(enumerate(self.dataset()))
        return self.__indexed_dataset

    def get_hyper_index(self, index: Optional[int] = None,
                        page_size: int = 10) -> Dict:
        """Read up to page_size live rows, skipping deleted positions."""
        if index is None:
            index = 0
        limit = len(self.dataset())
        assert type(index) is int and 0 <= index < limit
        assert type(page_size) is int and page_size > 0
        rows = self.indexed_dataset()
        cursor = index
        data = []
        while cursor < limit and len(data) < page_size:
            if cursor in rows:
                data.append(rows[cursor])
            cursor += 1
        return {
            "index": index,
            "data": data,
            "page_size": len(data),
            "next_index": cursor if cursor < limit else None,
        }
