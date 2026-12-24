from typing import List

def insertAtPosition(arr: List[int], X: int, P: int) -> List[int]:
    n = len(arr)

    for i in range(n - 1, P, -1):
        arr[i] = arr[i - 1]

    arr[P] = X
    return arr


# Input
arr = [10, 20, 30, 40, 50]
X = 99
P = 2

# Function call
result = insertAtPosition(arr, X, P)

# Output
print("Updated Array:", result)