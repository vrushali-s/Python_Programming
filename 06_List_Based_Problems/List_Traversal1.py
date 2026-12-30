size = int(input("Enter number of elements in a list : "))

numbers = []
for i in range(size):
    numbers.append(int(input(f"Enter {i+1} element : ")))

print("List elements are : ", numbers)
print("Total elements are : ", len(numbers))