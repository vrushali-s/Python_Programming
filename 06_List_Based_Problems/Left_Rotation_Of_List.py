def rotate_left(numbers , k):
    if numbers == []:
        return
    
    k = k % len(numbers)

    rotated_list = []
    for i in range(len(numbers)-k-1, len(numbers)):
        rotated_list.append(numbers[i])

    for i in range(k):
        rotated_list.append(numbers[i])

    return rotated_list

size = int(input("Enter number of elements in a list : "))

numbers = []
print(f"Enter {size} elements : ")
for i in range(size):
    value = int(input())
    numbers.append(value)

left = int(input("Enter number of elements to rotate left : "))
print("List after rotation : ", rotate_left(numbers, left))