# Tip calculator

def calculate_bill(total, tip_percentage):
    tip_amount = total * (tip_percentage / 100)
    total_bill = total + tip_amount
    return total_bill, tip_amount

total_bill, tip_amount = calculate_bill(48.50, 20)
print(f"Bill amount: {48.50:.2f}")
print(f"Tip percent: {20}")
print(f"Tip:   ${tip_amount:.2f}")
print(f"Total: ${total_bill:.2f}")