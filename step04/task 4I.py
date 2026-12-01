# Positive or negative until zero
while True:
    number = int(input("Enter a number (0 to stop): "))
    if number == 0:
        print("All done.")
        break
    if number > 0:
        print("Positive")
    elif number < 0:
        print("Negative")