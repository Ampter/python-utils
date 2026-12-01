from . import list, search
from .list import (
    average,
    chunk,
    median,
    most_common,
    slugify,
)
from .search import (
    binary,
    interpolation,
    jump,
    linear,
)
from .sort import (
    bubble,
    insertion,
    merge,
    min_max_sweep_sort,
    quick,
    radix,
    selection,
    swap,
)

__all__ = [
    "average",
    "binary",
    "bubble",
    "chunk",
    "insertion",
    "interpolation",
    "jump",
    "linear",
    "list",
    "median",
    "merge",
    "min_max_sweep_sort",
    "most_common",
    "quick",
    "radix",
    "search",
    "selection",
    "slugify",
    "swap",
]
