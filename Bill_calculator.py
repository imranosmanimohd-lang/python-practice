# Input from the user for bill calculation
meal_cost = float(input("Enter the meal cost: "))
tax_rate = 0.08
tip_rate = float(input("Enter your Tip rate (10,20,30): "))/100
tax_amount = meal_cost * tax_rate
tip_amount = meal_cost * tip_rate
total = meal_cost + tax_amount + tip_amount

#Final bill with all charges and cost
print("="*30)
print("    BILL AND JONES")
print("="*30)
print(f"   Meal Cost: ${meal_cost:.2f}")
print(f"   Tax(8%): ${tax_amount}")
print(f"   Tip: ${tip_amount}")
print(f"   Total: ${total:.2f}")
print("="*30)
print("   Thank You and visit again")
print("="*30)
