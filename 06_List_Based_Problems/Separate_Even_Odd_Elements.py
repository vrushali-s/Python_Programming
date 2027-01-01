def seperate_even_odd(numbers):
    EvenList = []
    OddList = []
    for num in numbers:
        if num % 2 == 0:
            EvenList.append(num)
        else:
            OddList.append(num)

    return EvenList, OddList

size = int(input("Enter the number of elements : "))
numbers = []
print(f"Enter {size} elements : ")
for i in range(size):
    value = int(input())
    numbers.append(value)

EvenList , OddList = seperate_even_odd(numbers)
print("Even numbers list = ", EvenList)
print("Odd numbers list = ", OddList)

