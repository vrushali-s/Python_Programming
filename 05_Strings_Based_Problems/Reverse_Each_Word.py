def reverse(s):
    rev = ""
    for i in range(len(s)-1, -1, -1):
        rev = rev + s[i]
    return rev

def reverse_each_word(s):
    words = s.split()
    rev_each_word = []
    for word in words:
        rev_each_word.append(reverse(word))
    return " ".join(rev_each_word)

InputString = input("Enter sentence : ")
OutputString = reverse_each_word(InputString)
print("After reversing each word : ", OutputString)
