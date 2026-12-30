def sum_list(numbers):
    total = 0
    for num in numbers:
        total += num

    return total

size = int(input("Enter number of elements in a list : "))

numbers = []
print(f"Enter {size} elements : ")
for i in range(size):
    value = int(input())
    numbers.append(value)

print("Sum of elements of list is : ", sum_list(numbers))