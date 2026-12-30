def remove_duplicates(numbers):
    unique_list = []
    for num in numbers:
        if num not in unique_list:
            unique_list.append(num)
    return unique_list

size = int(input("Enter number of elements in a list : "))

numbers = []
print(f"Enter {size} elements : ")
for i in range(size):
    value = int(input())
    numbers.append(value)

result = remove_duplicates(numbers)
print("After removing duplicates : ", result)