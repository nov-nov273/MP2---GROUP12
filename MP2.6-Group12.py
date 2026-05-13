decimal_num = int(input("Enter a decimal number: "))

num = decimal_num
result = ""

while num > 0:
    remainder = num % 2
    result = str(remainder) + result
    num = num // 2

if decimal_num == 0:
    result = "0"

print("The binary equivalent is:", result)