def find_longest_word(s):
    max_word = ""
    words = s.split()
    for word in words:
        if(len(word) > len(max_word)):
            max_word = word

    return max_word


InputString = input("Enter sentence : ")
print("Longest word is : ", find_longest_word(InputString))