def count_character_frequency(s, ch):
    count = 0

    if(len(ch) > 1 or len(ch) < 1):
        print("Invalid search character!!")
        return
    
    s = s.lower()
    ch = ch.lower()

    for i in range(len(s)):
        if(s[i] == ch):
            count = count + 1
    return count

InputString = input("Enter string : ")
target = input("Enter character to find its frequency : ")
count = count_character_frequency(InputString, target)
print(f"Frequency of {target} in given string is {count}")