def display_number_triangle(size):
    for i in range(1, size + 1, 1):
        for j in range(1, i + 1, 1):
            print(j, end = " ")
        print()
    

num = int(input("Enter number of rows : "))

display_number_triangle(num)