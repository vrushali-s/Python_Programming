def display(size):
    count = 1
    for i in range(1, size + 1):
        for k in range(1, (size - i) + 1):
            print(" ",end="")
        for j in range(1, i+1):
            print(count, end=" ")
            count = count+1 
        print()

number = int(input("Enter size : "))
display(number)