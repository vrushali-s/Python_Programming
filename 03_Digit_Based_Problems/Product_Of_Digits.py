def product_digits(no):
    product = 1

    if(no == 0):
        product = 0
        
    while(no != 0):
        digit = no % 10
        product *= digit
        no = no // 10

    return product

number = int(input("Enter number : "))

product = product_digits(number)

print("Product of all digits is : ", product)