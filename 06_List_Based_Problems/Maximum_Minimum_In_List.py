def max_min(numbers):
    max_element = numbers[0]
    min_element = numbers[0]
    for num in numbers:
        if num > max_element:
            max_element = num
        if num < min_element:
            min_element = num

    return max_element, min_element



size = int(input("Enter number of elements in a list : "))

numbers = []
print(f"Enter {size} elements : ")
for i in range(size):
    value = int(input())
    numbers.append(value)

maximum , minimum = max_min(numbers)
print(f"Maximum element is : {maximum}")
print(f"Minimum element is : {minimum}")