# python-utils

Utility functions and algorithms for Python.

## Sorting algorithms

`util.sort` provides the following sorting functions:

| Algorithm | Best case | Average case | Worst case | Measured speed |
| --- | --- | --- | --- | --- |
| `bubble` | O(n) | O(n²) | O(n²) | ~27.5 ms |
| `selection` | O(n²) | O(n²) | O(n²) | ~11.1 ms |
| `insertion` | O(n) | O(n²) | O(n²) | ~9.5 ms |
| `min_max_sweep_sort` | O(n²) | O(n²) | O(n²) | ~9.4 ms |
| `merge` | O(n log n) | O(n log n) | O(n log n) | ~0.30 ms |
| `quick` | O(n log n) | O(n log n) | O(n²) | ~0.21 ms |
| `radix` | O(d·n) | O(d·n) | O(d·n) | ~0.21 ms |

Measured speed is the median of 15 runs sorting 1,000 random integers in the range
0-99,999 with CPython 3.14 on Linux. Timings are hardware-dependent and intended
for relative comparison only. `radix` only works with non-negative integers.
