def display_repeated_num_centered_pyramid(size):
    for i in range(1, size + 1):
        for k in range(size-i):
            print(" ",end="")
        for j in range(1,2*i-1 + 1):
            print(i, end = "")
        print()
    

num = int(input("Enter number of rows : "))

display_repeated_num_centered_pyramid(num)



