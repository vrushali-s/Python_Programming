def check_perfect(no):
    total = 0
    for i in range(1, (no//2) + 1, 1):
            if(no % i == 0):
                total += i 
                
    return (no == total)

number = int(input("Enter number : "))

if(check_perfect(number)):
    print("It is a perfect number")
else:
    print("It is not a perfect number")