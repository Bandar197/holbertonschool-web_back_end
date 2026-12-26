# Pagination

Place the course file `Popular_Baby_Names.csv` in this directory and run
Python from here. The first row contains column names.

* `index_range` converts a one-based page to a half-open slice.
* `Server.get_page` validates the inputs and reads a cached slice.
* `Server.get_hyper` adds navigation links and the number of pages.
* `Server.get_hyper_index` walks the original row indices. Pass its
  `next_index` into the next call to keep a stable position across deletions.
