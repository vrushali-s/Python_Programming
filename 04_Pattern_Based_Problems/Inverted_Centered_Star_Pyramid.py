def display_inverted_centered_pyramid(size):
    for i in range(size, 0, -1):
        for k in range(size-i):
            print(" ",end="")
        for j in range(2*i-1):
            print("*", end = "")
        print()
    

num = int(input("Enter number of rows : "))

display_inverted_centered_pyramid(num)



