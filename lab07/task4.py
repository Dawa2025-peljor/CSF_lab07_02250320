def insertion_sort_trace(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
        print(f"Pass {i}: {arr}")
    return arr

# Test
arr = [9, 5, 1, 4, 3]
print("Original List:", arr)
insertion_sort_trace(arr.copy())