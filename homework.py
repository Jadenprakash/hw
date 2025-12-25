
total_bill = float(input("Enter the total bill amount: "))
amount_paid = float(input("Enter the amount paid: "))


due_amount = total_bill - amount_paid


if due_amount > 0:
    print("Customer still owes:", due_amount)
elif due_amount == 0:
    print("Bill fully paid. No due amount.")
else:
    print("Overpaid! Extra amount:", abs(due_amount))
