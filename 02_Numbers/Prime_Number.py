def check_prime(no):
    flag = True

    if((no == 0) or (no == 1) or (no < 0)):
        flag = False
        return flag
    
    for i in range(2, (no//2) + 1, 1):
        if(no % i == 0):
            flag = False
            break

    return flag



number = int(input("Enter number : "))
if(check_prime(number)):
    print("Number is prime")
else:
    print("Number is not prime")