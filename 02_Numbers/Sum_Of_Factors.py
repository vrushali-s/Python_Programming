def sum_factors(no):
    total = 0
    for i in range(1,no + 1,1):
        if(no % i == 0):
            total += i 

    return total

number = int(input("Enter number : "))

print("Sum of factors is : ",sum_factors(number))