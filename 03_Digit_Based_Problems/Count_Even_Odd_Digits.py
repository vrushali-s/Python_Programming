def count_even_odd_digits(no):
    count_even = 0
    count_odd = 0

    if(no == 0):
        count_even = 1
        
    while(no != 0):
        digit = no % 10

        if((digit % 2) == 0):
            count_even += 1
        else:
            count_odd += 1

        no = no // 10

    return count_even, count_odd

number = int(input("Enter number : "))

count_even , count_odd = count_even_odd_digits(number)

print("Count of even digits is : ", count_even)
print("Count of odd digits is : ", count_odd)