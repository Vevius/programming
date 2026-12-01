# Ask again until it is in range
number = int(input("Rate the movie (1-10): "))
if 1 <= number <= 10:
    print(f"You rated the movie {number}.")
else:
    print("Please enter 1 to 10.")