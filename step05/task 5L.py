# Use main()

item = input("Item: ")
price = float(input("Price: "))
quantity = int(input("Quantity: "))

def calculate_total(price, quantity):
    return price * quantity

def main():
    total = calculate_total(price, quantity)
    print(f"2 {item} cost ${total:.2f}")

if __name__ == "__main__":
    main()