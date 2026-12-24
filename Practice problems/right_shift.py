from typing import List

def rightShift(arr: List[int], K: int) -> List[int]:
    n = len(arr)

    if K >= n:
        return [0] * n

    return [0] * K + arr[:n-K]


# Input
arr = [10, 20, 30, 40, 50]
K = 2

# Function call
result = rightShift(arr, K)

# Output
print("Right Shift:", result)