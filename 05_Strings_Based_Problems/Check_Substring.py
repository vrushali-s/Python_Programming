def is_substrring(s,sub):
    if sub == "":
        return True
    
    if(len(sub) > len(s)):
        return False

    for i in range(len(s)-len(sub)+1):
        flag = True
        for j in range(len(sub)):
            if(s[i + j] != sub[j]):
                flag = False
                break

        if flag:
            return True
    return False

InputString = input("Enter string : ")
SubString = input("Enter substring : ")
if(is_substrring(InputString, SubString)):
    print("Substring is present")
else:
    print("Substring not found")