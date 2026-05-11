import time
import sys

# ---------- Counting versions ----------
def bubble_sort_count(arr):
    comparisons = 0
    swaps = 0
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
    return arr, comparisons, swaps

def insertion_sort_count(arr):
    comparisons = 0
    swaps = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                swaps += 1
                j -= 1
            else:
                break
        arr[j + 1] = key
        if j + 1 != i:   # if a move happened, the insertion itself isn't a swap
            pass          # but we already counted shifts as swaps
    return arr, comparisons, swaps

# For Quick Sort we count comparisons during partitioning
def quick_sort_count(arr):
    comparisons = [0]
    swaps = [0]

    def partition(arr, low, high):
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            comparisons[0] += 1
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                swaps[0] += 1
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        swaps[0] += 1
        return i + 1

    def qs(arr, low, high):
        if low < high:
            pi = partition(arr, low, high)
            qs(arr, low, pi - 1)
            qs(arr, pi + 1, high)

    arr_copy = arr.copy()
    qs(arr_copy, 0, len(arr_copy) - 1)
    return arr_copy, comparisons[0], swaps[0]

def merge_sort_count(arr):
    comparisons = [0]
    moves = [0]   # merges involve moving elements, not swaps; we count moves as "swaps"

    def merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            comparisons[0] += 1
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
            moves[0] += 1   # one append = one move
        while i < len(left):
            result.append(left[i])
            i += 1
            moves[0] += 1
        while j < len(right):
            result.append(right[j])
            j += 1
            moves[0] += 1
        return result

    def ms(arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = ms(arr[:mid])
        right = ms(arr[mid:])
        return merge(left, right)

    sorted_arr = ms(arr.copy())
    return sorted_arr, comparisons[0], moves[0]

# ---------- Memory usage (rough) ----------
def memory_usage(func, arr):
    # Returns approximate extra memory used (list overhead + recursion stack)
    import tracemalloc
    tracemalloc.start()
    func(arr.copy())
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak

# ---------- Compare on same dataset ----------
data = [64, 34, 25, 12, 22, 11, 90]
results = {}

# Bubble Sort
arr_copy = data.copy()
start = time.perf_counter()
_, comp, swaps = bubble_sort_count(arr_copy)
end = time.perf_counter()
results["Bubble Sort"] = (comp, swaps, end - start, memory_usage(bubble_sort_count, data))

# Insertion Sort
arr_copy = data.copy()
start = time.perf_counter()
_, comp, swaps = insertion_sort_count(arr_copy)
end = time.perf_counter()
results["Insertion Sort"] = (comp, swaps, end - start, memory_usage(insertion_sort_count, data))

# Quick Sort
start = time.perf_counter()
_, comp, swaps = quick_sort_count(data)
end = time.perf_counter()
results["Quick Sort"] = (comp, swaps, end - start, memory_usage(quick_sort_count, data))

# Merge Sort
start = time.perf_counter()
_, comp, swaps = merge_sort_count(data)
end = time.perf_counter()
results["Merge Sort"] = (comp, swaps, end - start, memory_usage(merge_sort_count, data))

# Print comparison table
print("\n{:<15} {:<12} {:<8} {:<12} {:<15}".format("Algorithm", "Comparisons", "Swaps", "Time (sec)", "Memory (bytes)"))
print("-" * 70)
for algo, (comp, swaps, t, mem) in results.items():
    print("{:<15} {:<12} {:<8} {:<12.6f} {:<15}".format(algo, comp, swaps, t, mem))