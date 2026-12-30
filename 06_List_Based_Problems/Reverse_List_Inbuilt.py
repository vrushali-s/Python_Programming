
size = int(input("Enter number of elements in a list : "))

numbers = []
print(f"Enter {size} elements : ")
for i in range(size):
    value = int(input())
    numbers.append(value)

print("/original : ",numbers)
print("Displaying using slicing : ",numbers[::-1])

print("/original : ",numbers)

numbers.reverse()
print("By using reverse inbuilt function : ",numbers)
