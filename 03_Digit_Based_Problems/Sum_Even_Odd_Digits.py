def sum_even_odd_digits(no):
    sum_even = 0
    sum_odd = 0
        
    while(no != 0):
        digit = no % 10

        if((digit % 2) == 0):
            sum_even += digit
        else:
            sum_odd += digit

        no = no // 10

    return sum_even, sum_odd

number = int(input("Enter number : "))

sum_even , sum_odd = sum_even_odd_digits(number)

print("Sum of even digits is : ", sum_even)
print("Sum of odd digits is : ", sum_odd)