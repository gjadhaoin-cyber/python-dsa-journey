def countFreq(n: int, k: int) -> list[int]:
    s = str(n)
    result = []

    for d in range(10):
        if s.count(str(d)) >= k:
            result.append(d)

    return result


n = int(input("Enter a number: "))
k = int(input("Enter k: "))

result = countFreq(n, k)

print("Output:", result)