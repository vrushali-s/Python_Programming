def sum_all_factors(no):
    total = 0
    for i in range(1,no + 1,1):
        if(no % i == 0):
            total += i 

    return total

def sum_proper_factors(no):
    total = 0
    for i in range(1, (no//2) + 1,1):
        if(no % i == 0):
            total += i 

    return total

number = int(input("Enter number : "))

print("Sum of all factors is : ",sum_all_factors(number))

print("Sum of proper factors is : ",sum_proper_factors(number))