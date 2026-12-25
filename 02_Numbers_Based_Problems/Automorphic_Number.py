def check_automorphic(no):
    digit_count = 0
    square = no * no
    original_no = no
    
    while(no != 0):
        digit_count += 1
        no = no // 10

    no = original_no

    while(digit_count != 0):
        no_digit = no % 10
        sq_digit = square % 10
        if(no_digit == sq_digit):
            digit_count -= 1
            no = no // 10
            square = square // 10
        else:
            break

    if(digit_count == 0):
        return True
    else:
        return False

number = int(input("Enter number : "))

if(check_automorphic(number)):
    print("It is a automorphic number")
else:
    print("It is not a automorphic number")