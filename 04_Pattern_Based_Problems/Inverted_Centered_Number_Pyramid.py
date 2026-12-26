def display_inverted_num_center_pyramid(size):
    for i in range(size,0,-1):
        for k in range(size-i):
            print(" ",end="")
        for j in range(1,2*i-1 + 1):
            print(j, end = "")
        print()
    

num = int(input("Enter number of rows : "))

display_inverted_num_center_pyramid(num)



