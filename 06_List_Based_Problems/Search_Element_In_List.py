def search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return None



size = int(input("Enter number of elements in a list : "))

numbers = []
print(f"Enter {size} elements : ")
for i in range(size):
    value = int(input())
    numbers.append(value)

target = int(input("Enter element to search : "))


print("Element found at index : ",search(numbers,target))
