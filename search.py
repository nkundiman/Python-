def linear_search(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1


numbers = [11, 2, 26, 18, 23]

result = linear_search(numbers, 18)
print("Linear search result:")
if result != -1:
    print(f"Found at index {result}")
else:
    print("Not found")


def binary_search(items, target):
    low = 0
    high = len(items) - 1

    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        elif items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1

sorted_numbers = sorted(numbers)
result = binary_search(sorted_numbers, 18)
print("\nBinary search result (sorted list):")
if result != -1:
    print(f"Found at index {result} in sorted list {sorted_numbers}")
else:
    print("Not found")