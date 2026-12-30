def reverse_list(numbers):
    rev = []
    for i in range(len(numbers)-1, -1, -1):
        rev.append(numbers[i])
    return rev



size = int(input("Enter number of elements in a list : "))

numbers = []
print(f"Enter {size} elements : ")
for i in range(size):
    value = int(input())
    numbers.append(value)

print("List after reversal : ",reverse_list(numbers))
