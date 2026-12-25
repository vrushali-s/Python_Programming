def display_factors(no):
    i = 1
    while(i <= no):
        if(no % i == 0):
            print(i)
        i += 1

number = int(input("Enter number : "))

display_factors(number)