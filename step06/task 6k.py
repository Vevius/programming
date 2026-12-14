# Sort both ways

scores = [48, 52, 45, 50, 47]

print("Fastest first: " + str(sorted(scores)))
print("Slowest first: " + str(sorted(scores, reverse=True)))
print("Original:      " + str(scores))