def second_largest(arr):
    if len(arr) < 2:
        return "Array must have at least two elements"
    largest = second = float('-inf')
    for num in arr:
        if num > largest:
            second = largest
            largest = num
        elif largest > num > second:
            second = num
    if second == float('-inf'):
        return "No second largest element (all elements may be equal)"
    return second
n = int(input("Enter number of elements: "))
arr = list(map(int, input("Enter the elements: ").split()))
result = second_largest(arr)
print("Second largest element is:", result)