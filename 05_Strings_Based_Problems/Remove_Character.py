def remove_character(s, target):
    if((len(target) > 1) or (len(target) < 1)):
        print("Invalid length of character!!")
        return None

    updated = ""
    for i in range(len(s)):
        if(s[i] == target):
            continue
        else:
            updated = updated + s[i]
    
    return updated

InputString = input("Enter string : ")
target = input("Enter character to be removed : ")
OutputString = remove_character(InputString, target)
print(f"String after replacement : {OutputString}")