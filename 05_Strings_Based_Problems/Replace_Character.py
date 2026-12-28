def replace_characters(s, old, new):
    if((len(old) > 1) or (len(old) < 1) or (len(new) > 1) or (len(new) < 1)):
        print("Invalid length of old or new character!!")
        return None

    replaced = ""
    for i in range(len(s)):
        if(s[i] == old):
            replaced = replaced + new
        else:
            replaced = replaced + s[i]
    
    return replaced

InputString = input("Enter string : ")
old = input("Enter character which should be replaced : ")
new = input("Enter character to be replaced with : ")
OutputString = replace_characters(InputString, old, new)
print(f"String after replacement : {OutputString}")