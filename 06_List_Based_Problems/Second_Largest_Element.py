def second_largest(numbers):
    largest = numbers[0]
    second = None
    for num in numbers:
        if num > largest:
            second = largest
            largest = num
        elif num < largest and (second is None or num > second):
            second = num
    return second

size = int(input("Enter number of elements in a list : "))

numbers = []
print(f"Enter {size} elements : ")
for i in range(size):
    value = int(input())
    numbers.append(value)

print("Second largest element is : ",second_largest(numbers))