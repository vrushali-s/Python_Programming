size = int(input("Enter number of elements in a list : "))

numbers = []
for i in range(size):
    numbers.insert(i, int(input(f"Enter {i+1} element : ")))


for number in numbers:
    print(number)
    
print("Total elements are : ", len(numbers))