def count_digits(num):
    counter = 0
    if(num == 0):
        counter = 1
    while(num != 0):
        counter = counter + 1
        num = num//10
    return counter

def check_armstrong(no):
    original = no
    power = count_digits(no)
    total = 0
    while(no != 0):
        digit = no % 10
        total = total + digit ** power
        no = no // 10
    return (total == original)

number = int(input("Enter number : "))

result = check_armstrong(number)

if(result):
    print("Number is armstrong")
else:
    print("Number is not armstrong")