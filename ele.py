# Set cost per unit
cost_per_unit = 5

# Get the number of units from the user
units = float(input("Enter the number of electricity units consumed: "))

# Calculate initial bill
total_bill = units * cost_per_unit

# Check if discount is applicable
if total_bill > 1000:
    discount = total_bill * 0.10  # 10% discount
    total_bill -= discount
    print(f"A 10% discount of ₹{discount:.2f} ha
