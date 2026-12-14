# Numbered menu

def main():
    menu = ["Chips", "Pretzels", "Popcorn", "Trail mix"]
    for i, item in enumerate(menu, start=1):
        print(f"{i}. {item}")

print("--- Snack Menu ---")
main()