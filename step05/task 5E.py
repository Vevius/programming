# Even or odd

number = int(input("Enter a number: "))

is_even = number % 2 == 0
print(f"{number} is {'even' if is_even else 'odd'}.")