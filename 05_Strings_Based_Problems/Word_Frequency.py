def count_word_frequency(s):
    words = s.lower().split()
    unique = []
    for word in words:
        if word not in unique:
            unique.append(word)
    for i in range(len(unique)):
        count = 0
        for word in words:
            if(word == unique[i]):
                count += 1
        print(unique[i], " = ", count)



InputString = input("Enter string : ")
count_word_frequency(InputString)