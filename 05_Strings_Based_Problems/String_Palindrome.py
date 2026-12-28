def reverse(s):
    rev_s = "" 
    for i in range(len(s)-1, -1, -1):
        rev_s = rev_s + s[i]
    return rev_s


def is_palindrome(s):
    rev = reverse(s)
    return s == rev


InputString = input("Enter string : ")
if(is_palindrome(InputString)):
    print("String is palindrome")
else:
    print("String is not palindrome")