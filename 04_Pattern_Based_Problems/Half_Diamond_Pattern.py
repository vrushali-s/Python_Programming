def display_half_diamond(size):
    for i in range(1,size+1):
        for j in range(1,i+1):
            print("*", end="")
        print()
    for i in range(size-1, 0, -1):
        for j in range(1,i+1):
            print("*",end="")
        print()

number = int(input("Enter number : "))
display_half_diamond(number)