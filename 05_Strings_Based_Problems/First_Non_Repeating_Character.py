def find_first_non_repeating(s):
    for i in range(len(s)):
        ch = s[i]
        count = 0
        for j in range(len(s)):
            if(j == i):
                continue
            elif(ch == s[j]):
                count = count+1
        if(count == 0):
            return ch
    return None



InputString = input("Enter string : ")
print("First non repeating character is : ", find_first_non_repeating(InputString))