def display_invert_repeat_centered_pyramid(size):
    for i in range(size, 0, -1):
        for k in range(size-i):
            print(" ",end="")
        for j in range(1,2*i-1 + 1):
            print(i, end = "")
        print()
    

num = int(input("Enter number of rows : "))

display_invert_repeat_centered_pyramid(num)



