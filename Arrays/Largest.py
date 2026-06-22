def find_largest(arr):
    max_elem = 0
    for num in arr:
        if num > max_elem:
            max_elem = num
    return max_elem

arr = [10,20,4,45,99]

print("Largest element:",find_largest(arr))