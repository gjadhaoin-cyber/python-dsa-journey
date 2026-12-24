def anagram(n1: int, n2: int) -> bool:
    return sorted(str(n1)) == sorted(str(n2))


# Input
n1 = 1221
n2 = 1212

# Function call
result = anagram(n1, n2)

# Output
print("Anagram:", result)