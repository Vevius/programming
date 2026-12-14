# Counting the passing scores

scores = [88, 64, 92, 71, 55, 79, 100]

if __name__ == "__main__":
    passing_scores = [score for score in scores if score >= 70]
    print(str(len(passing_scores)) + " of " + str(len(scores)) + " scores are passing.")