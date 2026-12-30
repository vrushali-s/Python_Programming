def find_common_elements(list1,list2):
    common = []
    for i in range(len(list1)):
        for j in range(len(list2)):
            if list1[i] == list2[j] and list1[i] not in common:
                common.append(list1[i])
    return common

size1 = int(input("Enter number of elements in a list 1 : "))

list1 = []
print(f"Enter {size1} elements : ")
for i in range(size1):
    value = int(input())
    list1.append(value)

size2 = int(input("Enter number of elements in a list 2 : "))

list2 = []
print(f"Enter {size2} elements : ")
for i in range(size2):
    value = int(input())
    list2.append(value)


print("List of common elements is : ", find_common_elements(list1,list2))