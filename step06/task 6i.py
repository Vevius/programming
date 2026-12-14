# Lowest and which day

temperatures = [61, 58, 67, 72, 64, 59, 70]

lowest = min(temperatures)
day = temperatures.index(lowest)
print(f"Lowest: {lowest} on day {day + 1}")