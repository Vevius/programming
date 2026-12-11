# Letter grade

def letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

for score in [84]:
    print(f"Score: {score}")
    print(f"Letter Grade: {letter_grade(score)}")