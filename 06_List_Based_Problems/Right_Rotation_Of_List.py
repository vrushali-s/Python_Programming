def rotate_right(numbers , k):
    if numbers == []:
        return
    
    k = k % len(numbers)

    rotated_list = []

    for i in range(len(numbers)-k,len(numbers)):
        rotated_list.append(numbers[i])

    for i in range(0,len(numbers)-k):
        rotated_list.append(numbers[i])

    return rotated_list

size = int(input("Enter number of elements in a list : "))

numbers = []
print(f"Enter {size} elements : ")
for i in range(size):
    value = int(input())
    numbers.append(value)

right = int(input("Enter number of elements to rotate right : "))
print("List after rotation : ", rotate_right(numbers, right))