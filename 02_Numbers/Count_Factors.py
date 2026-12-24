def count_factors(no):
    count = 0
    for i in range(1,no + 1,1):
        if(no % i == 0):
            count += 1

    return count

number = int(input("Enter number : "))

print("Number of factors are : ",count_factors(number))