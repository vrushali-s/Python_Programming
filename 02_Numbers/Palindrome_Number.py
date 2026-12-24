def check_palindrome(no):
    rev = 0
    while(no != 0):
        digit = no % 10
        rev = rev * 10 + digit
        no = no // 10
    return rev


number = int(input("Enter number : "))

reverse = check_palindrome(number)

if(number == reverse):
    print("Number is palindrome")
else:
    print("Number is not palindrome")