import random

number = random.randint(0, 37)

if number == 37:
    spin = "00"
else:
    spin = str(number)

print(f"The spin resulted in {spin}...")

if spin == "0" or spin == "00":
    print(f"Pay {spin}")
else:
    print(f"Pay {spin}")
    
    red_spaces = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
    
    if number in red_spaces:
        print("Pay Red")
    else:
        print("Pay Black")
        
    if number % 2 == 1:
        print("Pay Odd")
    else:
        print("Pay Even")
        
    if 1 <= number <= 18:
        print("Pay 1 to 18")
    else:
        print("Pay 19 to 36")
