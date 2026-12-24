
def shuffleArray(arr, n):
    result = []

    for i in range(n):
        result.append(arr[i])
        result.append(arr[i + n])

    return result


# Main program
arr = [2, 5, 1, 3, 4, 7]
n = 3

print("Original Array:", arr)
print("Shuffled Array:", shuffleArray(arr, n))
