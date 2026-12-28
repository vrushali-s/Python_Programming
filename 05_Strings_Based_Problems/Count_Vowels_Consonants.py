def count(s):
    count_vowel = 0
    coun_conso = 0
    s = s.lower()
    for i in range(len(s)):
        #(s[i] == 'a') or(s[i] == 'e') or (s[i] == 'i') or (s[i] == 'o') or (s[i] == 'u')
        if(s[i] in "aeiou"):                                        
            count_vowel += 1
        elif((s[i] >= 'a') and (s[i] <= 'z')):
            coun_conso += 1

    return count_vowel, coun_conso


InputString = input("Enter string : ")
countV , countC = count(InputString)
print("Count of vowels = ", countV)
print("Count of consonants = ", countC)