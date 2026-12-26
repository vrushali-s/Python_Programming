def display(size):
    for i in range(1,size, 1):
        for k in range(1, (size - i) + 1):
            print(" ",end="")
        for j in range(1, (2*i - 1) + 1):
            if(j == 1 or j == 2*i-1):
                print("*",end="")
            else:
                 print(" ",end="")
        print()
    for i in range(size, 0 , -1):
            for k in range(1, (size - i) + 1):
                print(" ",end="")
            for j in range(1, (2*i - 1) + 1):
                if(j == 1 or j == 2*i-1):
                    print("*",end="")
                else:
                        print(" ",end="")
            print()

number = int(input("Enter number : "))
display(number)