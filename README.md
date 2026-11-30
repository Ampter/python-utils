# python-utils

Utility functions and algorithms for Python.

## Sorting algorithms

`util.sort` provides the following sorting functions:

| Algorithm            | Best case  | Average case | Worst case | Measured speed |
| -------------------- | ---------- | ------------ | ---------- | -------------- |
| `bubble`             | O(n)       | O(n²)        | O(n²)      | ~27.5 ms       |
| `selection`          | O(n²)      | O(n²)        | O(n²)      | ~11.1 ms       |
| `insertion`          | O(n)       | O(n²)        | O(n²)      | ~9.5 ms        |
| `min_max_sweep_sort` | O(n²)      | O(n²)        | O(n²)      | ~9.4 ms        |
| `merge`              | O(n log n) | O(n log n)   | O(n log n) | ~0.30 ms       |
| `quick`              | O(n log n) | O(n log n)   | O(n²)      | ~0.21 ms       |
| `radix`              | O(d·n)     | O(d·n)       | O(d·n)     | ~0.21 ms       |

Measured speed is the median of 15 runs sorting 1,000 random integers in the range
0-99,999 with CPython 3.14 on Linux. Timings are hardware-dependent and intended
for relative comparison only. `radix` only works with non-negative integers.

## Searching algorithms

`util.search` provides the following search functions. All of them return the index of the target, or `-1` if it is not found:

| Algorithm       | Best case | Average case | Worst case | Measured speed |
| --------------- | --------- | ------------ | ---------- | -------------- |
| `linear`        | O(1)      | O(n)         | O(n)       | ~1.61 ms       |
| `jump`          | O(1)      | O(√n)        | O(√n)      | ~17.7 µs       |
| `binary`        | O(1)      | O(log n)     | O(log n)   | ~1.26 µs       |
| `interpolation` | O(1)      | O(log log n) | O(n)       | ~0.71 µs       |

Measured speed is the average time per search, taking the best of 3 runs of 400 searches (half hits, half likely misses) on a sorted list of 100,000 unique random integers. Timings are hardware-dependent and intended for relative comparison only.

`linear` works on any iterable. `binary` and `jump` require a sorted sequence. `interpolation` requires a sorted sequence of numbers and is only fast when the values are roughly uniformly distributed.
