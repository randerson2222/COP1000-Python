import csv
import time
import random

filename = "data.csv"
header = "Value"

def input_int(message: str):
  while True:
    try:
      return int(input(message).strip())
    except ValueError:
      print("Please enter an integer.")

def load_data(filename, header):
  values = []
  with open(filename, mode='r') as file:
      reader = csv.DictReader(file)
      for row in reader:
          values.append(int(row[header]))
  return values

def display_summary(values, filename):
    print(f"Successfully read {len(values)} values from {filename}.")
    print(f"Minimum value: {min(values)}")
    print(f"Maximum value: {max(values)}")
    print("First 10 values:")
    print(" ".join(map(str, values[:10])))

def linear_search(data, target):
    for index, value in enumerate(data):
        if value == target:
            return True, index
    return False, -1

def binary_search(data, target):
    low = 0
    high = len(data) - 1
    while low <= high:
        mid = (low + high) // 2
        if data[mid] == target:
            return True, mid
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return False, -1

def bubble_sort(data):
    # Create a copy to avoid mutating the original dataset
    sorted_data = list(data)
    n = len(sorted_data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if sorted_data[j] > sorted_data[j + 1]:
                sorted_data[j], sorted_data[j + 1] = sorted_data[j + 1], sorted_data[j]
    return sorted_data

def measure_func_time(title: str, func):
  start_time = time.perf_counter()
  return_value = func()
  end_time = time.perf_counter()
  elapsed_time = end_time - start_time
  print(f"{title}: {elapsed_time:.8f} seconds")
  return elapsed_time, return_value

def measure_sort_time(title: str, data, sort_func):
  return measure_func_time(title, lambda: sort_func(data))

def measure_search_time(title: str, data, target, search_func):
  return measure_func_time(title, lambda: search_func(data, target))

def print_results_to_file(results_dict, filename):
  with open(filename, "w", encoding="utf-8") as file:
    file.write("Searching and Sorting Performance Results\n")
    for size, time_results in results_dict.items():
      file.write(f"\nDataset Size: {size}\n")
      file.write(f"Bubble Sort: {time_results["bubble_sort"]:.8f} seconds\n")
      file.write(f"Built-In Sort: {time_results["sorted"]:.8f} seconds\n")

def main():
  print("Searching and Sorting Performance Analyzer\n")
  values = load_data(filename, header)
  if values:
    display_summary(values, filename)
    
    # Sort the values using Bubble Sort
    bubble_sorted_values = bubble_sort(values)
    
    print("\nBubble Sort Sample:")
    # Display first 10 elements of the sorted result
    print(" ".join(map(str, bubble_sorted_values[:10])))
    
    # Example search demonstration
    print("\n--- Search Demonstration ---")
    target = input_int("Enter a value to search for: ")
    
    print("\nLinear Search:")
    found, index = linear_search(values, target)
    if found:
        print(f"{target} was found at index {index}.")
    else:
        print(f"{target} was not found.")

    print("\nBinary Search:")
    # Binary search requires sorted data
    sorted_values = sorted(values)
    found, index = binary_search(sorted_values, target)
    if found:
        print(f"{target} was found (in sorted data [sorted using sorted()] at index {index}).")
    else:
        print(f"{target} was not found.")

    assert bubble_sorted_values == sorted_values, "bubble sort result does not match built in sort"

    print("\nPerformance Results")
    measure_sort_time("Bubble Sort", values, bubble_sort)
    measure_sort_time("Python Built-In Sort", values, sorted)
    time_val, return_tup = measure_search_time("Linear Search", values, target, linear_search)
    found, index = return_tup
    print(f"time: {time_val:.8f}, found: {found}, index: {index}")
    time_val, return_tup = measure_search_time("Binary Search", sorted_values, target, binary_search)
    found, index = return_tup
    print(f"time: {time_val:.8f}, found: {found}, index: {index}")

    sizes_of_data = {
        100: [],
        500: [],
        1000: []
    }
    for size in sizes_of_data:
      sizes_of_data[size] = [random.randint(1, 10000) for _ in range(size)]
    
    sizes_results = {
        100: {"bubble_sort": -1.0,
              "sorted": -1.0},
        500: {"bubble_sort": -1.0,
              "sorted": -1.0},
        1000: {"bubble_sort": -1.0,
               "sorted": -1.0}
    }
    print("\nDataset Size Comparison")
    for size, dataset in sizes_of_data.items():
      print(f"\n{size} Values")
      # print(len(dataset))
      sizes_results[size]["bubble_sort"], _ = measure_sort_time("Bubble Sort", dataset, bubble_sort)
      sizes_results[size]["sorted"], _ = measure_sort_time("Built-In Sort", dataset, sorted)
    print_results_to_file(sizes_results, "results.txt")
    #############
  else:
    print(f"No values were read from {filename}.")

main()
