def count_frequency(s,ch):
    count = 0
    for i in range(len(s)):
        if(s[i] == ch):
            count = count+1
    return count

def check_anagram(s1,s2):
    s1 = s1.lower()
    s2 = s2.lower()

    if(len(s1) == len(s2)):
        for i in range(len(s1)):
            ch = s1[i]
            freq1 = count_frequency(s1, ch)
            freq2= count_frequency(s2, ch)
            if(freq1 == freq2):
                continue
            else:
                return False
        return True
    else:
        return False

InputString1 = input("Enter first string : ")
InputString2 = input("Enter second string : ")

if(check_anagram(InputString1, InputString2)):
    print("Strings are anagram")
else:
    print("Strings are not anagram")