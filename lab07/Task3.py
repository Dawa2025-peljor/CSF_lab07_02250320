def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# Test
arr = [9, 5, 1, 4, 3]
print("Original List:", arr)
sorted_arr = insertion_sort(arr.copy())
print("Sorted List:", sorted_arr)