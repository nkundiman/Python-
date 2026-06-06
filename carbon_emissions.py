def linear_search(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
        return -1
    numbers = [1, 2, 3, 4, 5]
    print(linear_search(numbers, 3))
    
    