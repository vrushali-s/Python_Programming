def remove_duplicates(s):
    non_duplicate = "" 
    for i in range(len(s)):
        if(s[i] not in non_duplicate):
            non_duplicate = non_duplicate + s[i]
    return non_duplicate

InputString = input("Enter string : ")
print("After removing duplicate characters : ", remove_duplicates(InputString))