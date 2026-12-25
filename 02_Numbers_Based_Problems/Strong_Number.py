def factorial(no):
    fact = 1
    for i in range(1,no + 1,1):
        fact *= i
    return fact

def check_strong(no):
    original = no
    fact_result = 0
    fact_sum = 0
    
    while(no != 0):
        digit = no % 10
        no = no // 10
        fact_result = factorial(digit)
        fact_sum += fact_result

    return (fact_sum == original)



number = int(input("Enter number : "))

if(check_strong(number)):
    print("It is a strong number")
else:
    print("It is not a strong number")