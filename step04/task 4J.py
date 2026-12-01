# Average of five test scores
total = 0
for i in range(5):
    total += int(input("Test score: "))

average = total / 5
print(f"Average: {average}")