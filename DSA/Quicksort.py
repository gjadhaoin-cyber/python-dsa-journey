
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]

    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]

    return quick_sort(left) + [pivot] + quick_sort(right)


numbers = [45, 23, 89, 12, 67, 34, 10]

print("Original array:", numbers)

sorted_array = quick_sort(numbers)

print("Sorted array:", sorted_array)
