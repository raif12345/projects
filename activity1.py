def due_amount(bill,paid):
    return bill - paid
bill = float(input("enter the total bill:"))
paid = float(input("enter the amount paid:"))
print("due amount:", due_amount(bill,paid))    