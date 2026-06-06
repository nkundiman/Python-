# Big O practice examples

numbers = [1, 2, 3, 4, 5]

# O(1) - constant time
print("First item:", numbers[0])

# O(n) - linear time
print("\nLinear scan:")
for item in numbers:
    print(item)

# O(n^2) - quadratic time
print("\nPair combinations:")
for i in range(len(numbers)):
    for j in range(len(numbers)):
        print(numbers[i], numbers[j])