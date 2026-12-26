def display_square(size):
    for i in range(1, size + 1, 1):
        for j in range(1, size + 1, 1):
            print("*", end = " ")
        print()
    

num = int(input("Enter number of rows : "))

display_square(num)