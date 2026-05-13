year = int(input("Enter a year: "))

animals = [
    "Monkey",
    "Rooster",
    "Dog",
    "Pig",
    "Rat",
    "Ox",
    "Tiger",
    "Hare",
    "Dragon",
    "Snake",
    "Horse",
    "Sheep"
]

index = year % 12

print("The animal is", animals[index])
