def reverse(s):
    rev_string = ""
    for i in range(len(s)-1,-1,-1):
        rev_string = rev_string + s[i]
    return rev_string


InputString = input("Enter string : ")
print("Before reversal : ",InputString)
print("After reversal : ",reverse(InputString))