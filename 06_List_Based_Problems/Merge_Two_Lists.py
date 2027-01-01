def merge_lists(list1, list2):
    merged = []
    for num in list1:
        merged.append(num)
    for num in list2:
        merged.append(num)
    return merged

size1 = int(input("Enter the number of elements in list 1 : "))
list1 = []
print(f"Enter {size1} elements : ")
for i in range(size1):
    value = int(input())
    list1.append(value)

size2 = int(input("Enter the number of elements in list 2 : "))
list2 = []
print(f"Enter {size2} elements : ")
for i in range(size2):
    value = int(input())
    list2.append(value)

FinalList = merge_lists(list1,list2)
print("Merged list is : ", FinalList)