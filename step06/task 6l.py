# Average with a function

scores = [17, 0, 10, 7]

def calculate_average(numbers):
    return sum(numbers) / len(numbers) if numbers else 0

print("Average score:", calculate_average(scores))
print("Test score:", calculate_average(scores) * 10)