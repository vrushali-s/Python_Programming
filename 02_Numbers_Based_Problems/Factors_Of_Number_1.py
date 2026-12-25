def display_factors(no):
    for i in range(1, no + 1, 1):
        if(no % i == 0):
            print(i)

number = int(input("Enter number : "))

display_factors(number)