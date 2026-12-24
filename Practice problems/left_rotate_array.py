
def rotateArray(arr, r):
    n = len(arr)

    if n == 0:
        return []

    r = r % n

    rotated = arr[r:] + arr[:r]

    return rotated


# Main program
arr = [1, 2, 3, 4, 5, 6, 7]
r = 3

print("Original Array:", arr)
print("Left Rotated Array:", rotateArray(arr, r))
