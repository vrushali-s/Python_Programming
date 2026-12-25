def check(no,target):
    bFlag = False

    if(target < 0 or target > 9):
        return False
    
    if((no == 0) and (target == 0)):
        return True
    
    if(no < 0):
        no = -no
        
    while(no != 0):
        digit = no % 10
        if(digit == target):
            bFlag = True 
            break
        no = no // 10

    return bFlag

number = int(input("Enter number : "))

search = int(input("Enter digit to search : "))

if(check(number,search)):
    print(search," is present")
else:
    print(search," is not present")