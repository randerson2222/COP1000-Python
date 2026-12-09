# Project Title
## Searching and Sorting Performance Analyzer
# Description
The application tests different searching and sorting algorithms,
recording how long each algorithm takes on the same data.
It also tests how different alorithms scale in time for small and
large sets of data.
# Searching Algorithms
## Linear Search
It starts at the beginning of the list and checks each item one by one (linearly)
until it either finds the target value or reaches the end of the collection.
It does not require the data to be sorted. It works on any list.
- In the best case it will finish in one unit of time, if the target is the very first element.
- In the worst case, it will finish in n units of time, n being the number of elements in the list,
because it may have to look at every single item if the target is at the end or not in the list.
## Binary Search
It uses a divide-and-conquer strategy. It starts by looking at the middle element of the list:
- If the middle element is the target, it stops.
- If the target is smaller than the middle element, it discards the right half and searches the left half.
- If the target is larger, it discards the left half and searches the right half.
- It repeats this process until the value is found or no elements are left to search.
It requires sorted data.
If the list is unsorted, the relationship of "greater than" or "less than" the middle element
cannot be used to discard halves.
- In the best case it will finish in one unit of time,
if the target is exactly at the middle on the first check.
- In the worst case, it will finish in log(n) units of time, n being the number of elements in the list.
With each step, the search space is cut in half, making it extremely fast even for millions of elements.
# Sorting Algorithms
## Bubble Sort
Bubble Sort is a simple comparison-based sorting algorithm.
It repeatedly steps through the list, compares adjacent elements,
and swaps them if they are in the wrong order.
This process is repeated until no more swaps are needed, which indicates that the list is sorted.
It is named 'Bubble Sort' because smaller elements 'bubble' to the top of the list.
- In the best case, it will finish in n units of time (if the list is already sorted).
- In the worst case, it will finish in n^2 units of time, making it highly inefficient for large datasets.

## Python's Built-In Sorting Method
Python's built-in `sorted()` and `.sort()` methods utilize an algorithm called Timsort.
Timsort is a highly optimized, stable hybrid sorting algorithm derived from merge sort and insertion sort.
It is designed to perform exceptionally well on many kinds of real-world data by finding pre-sorted segments
(runs) and merging them efficiently.
- In the best case, it will finish in n units of time (if the list is already sorted).
- In the worst case, it will finish in (n log n) units of time.
- Efficiency: Extremely fast because it is implemented in C under the hood,
making it vastly superior to manual Python implementations like Bubble Sort.
# Performance Comparison
As the size of the dataset increased from 100 to 1,000 elements,
I observed a large change in execution time for Bubble Sort,
while Python's built-in sort (Timsort) scaled very well:
- 100 elements: Bubble Sort took ~0.00043 seconds, while Built-In Sort took ~0.00001 seconds.
- 500 elements: Bubble Sort took ~0.01378 seconds, while Built-In Sort took ~0.00006 seconds.
- 1,000 elements: Bubble Sort took ~0.05476 seconds, while Built-In Sort took ~0.00012 seconds.

### Which approach performed better?
Python's Built-In Sort performed significantly better.
As the dataset size grew by a factor of 10 (from 100 to 1,000),
the Bubble Sort runtime increased by over 120 times (demonstrating its quadratic O(n^2) complexity).
In contrast, Python's Built-In Sort runtime scaled almost linearly,
remaining extremely fast (under 0.0002 seconds) due to its efficient O(n log n) Timsort algorithm
implemented in optimized C code.

# Complexity Analysis
Algorithms slow down at different rates because of their Time Complexity (Big O),
which describes how the number of required operations grows relative to the input size (n):

- Quadratic Growth (O(n^2)) - e.g., Bubble Sort:
  
  These algorithms require nested iterations.

  If the dataset size doubles (2n), the operations quadruple (4n^2).

  This is why Bubble Sort slows down drastically even with small increases in data.
   
- Linearithmic Growth (O(n log n)) - e.g., Timsort / Built-In Sort:
  
  These algorithms divide problems into smaller sub-problems.
  
  The number of operations grows slightly faster than linear,
  meaning they scale efficiently even as datasets grow extremely large.

- Logarithmic Growth (O(log n)) - e.g., Binary Search:

  These algorithms split the dataset in half at each step.
  
  Doubling the size of the dataset only adds a single additional operation,
  making them extremely fast and resistant to performance drops.

# How to Run the Program
Open the notebook in Colab (or other IPython notebook compatible software) and run all cells,
top to bottom.

Or, ensure all `.py` files are in the same directory and run `main.py` like this:

`python main.py`

Run `make_csv.py` first if `data.csv` file is missing.
Customize `min_int` , `max_int` , and `num_ints` values if you like.

`python make_csv.py`

# Python Concepts Used
1. **File I/O and Content Reading (`csv` module)**:
   
   Generating, reading, and writing CSV/text files utilizing standard contexts 
   (`with open(...)`).

2. **Type Hinting**:
   
   Incorporating explicit return types and argument types within key module subroutines
   (`def input_int(message: str) -> int`).

3. **Precision Timing (`time.perf_counter`)**:
   
   Utilizing Python's high-precision timing fucntions to construct execution benchmarks.

4. **Lambda Functions (Anonymous Functions)**:

   Dynamically wrapping function executions within benchmarking frameworks
   (`lambda: sort_func(data)`).

5. **List Comprehensions and Sequence Copying**:

   Generating randomized integer sequences cleanly
   (`[random.randint(1, 10000) for _ in range(size)]`)
   and copying list objects (`list(data)`) to prevent unintended state mutation.
