# Add numbers until zero
total = 0
while True:
    number = int(input("Enter a number (0 to stop): "))
    if number == 0:
        break
    total = total + number
print(f"The total is {total}")