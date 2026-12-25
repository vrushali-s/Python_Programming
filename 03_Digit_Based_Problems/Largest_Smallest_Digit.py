def largest_smallest_digit(no):
    max_digit = float("-inf")
    min_digit = float("inf")

    if(no == 0):
        max_digit = min_digit = 0
        return max_digit, min_digit
    
    if(no < 0):
        no = -no
        
    while(no != 0):
        digit = no % 10

        if(digit < min_digit):
            min_digit = digit
        if(digit > max_digit):
            max_digit = digit

        no = no // 10

    return max_digit, min_digit

number = int(input("Enter number : "))

max_digit , min_digit = largest_smallest_digit(number)

print("Maximum digit is : ", max_digit)
print("Minimum digit is : ", min_digit)