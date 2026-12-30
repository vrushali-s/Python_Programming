def move_zeros(numbers):
    modified = []
    count = 0
    for i in range(len(numbers)):
        if numbers[i] == 0:
            count += 1
        if (numbers[i] != 0):
            modified.append(numbers[i])

    for i in range(count):
        modified.append(0)

    return modified

size = int(input("Enter number of elements in a list : "))

numbers = []
print(f"Enter {size} elements : ")
for i in range(size):
    value = int(input())
    numbers.append(value)

print("List after modification : ", move_zeros(numbers))