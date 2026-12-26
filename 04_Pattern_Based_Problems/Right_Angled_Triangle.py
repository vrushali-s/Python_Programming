def display_triangle(size):
    for i in range(1, size + 1, 1):
        for j in range(1, i + 1, 1):
            print("*", end = " ")
        print()
    

num = int(input("Enter number of rows : "))

display_triangle(num)