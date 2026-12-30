def count_words(s):
    count = 0
    for i in range(len(s)):
        if not s[i].isspace():
            if i == 0 or (s[i-1] == " " and s[i] != " "):
                count += 1
    return count

InputString = input("Enter string : ")
print("Count of words are : ", count_words(InputString))