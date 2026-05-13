print ("do you want to encode or decode???????")

case = input("enter 'encode' or 'decode': ")

msg = input("enter a message: ")
shft = int(input("enter a shift amount: "))

result = ""

match case:

    case "encode":
            shft = shft
    case "decode":
            shft = -shft

for i in range(len(msg)):
    char = msg[i]
    if char.isupper():
        result += chr((ord(char) + shft - 65) % 26 + 65)
    elif char.islower():
        result += chr((ord(char) + shft - 97) % 26 + 97)
    else:
        result += char

print("message: " + msg)
print("shift amount:" + str(shft))
print("----------------------------------")
print("shifted msg: " + result)