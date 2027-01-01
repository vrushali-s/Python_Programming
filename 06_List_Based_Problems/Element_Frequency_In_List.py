def element_frequency(numbers):
    unique = []
    for i in range(len(numbers)):
        if numbers[i] not in unique:
            unique.append(numbers[i])
            
    for i in range(len(unique)):
        count = 0
        for j in range(len(numbers)):
            if unique[i] == numbers[j]:
                count += 1
        print(f"Element = {unique[i]} : Freq = {count}")

size = int(input("Enter the number of elements : "))
numbers = []
print(f"Enter {size} elements : ")
for i in range(size):
    value = int(input())
    numbers.append(value)

element_frequency(numbers)