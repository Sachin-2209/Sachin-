# Ex. No. 2 - Electricity Billing System Using Conditional Statements and Loops
# Fixes: rejects negative / non-numeric units and invalid customer counts.


def calculate_bill(units):
    if units <= 100:
        bill = units * 1.50
    elif units <= 200:
        bill = 100 * 1.50 + (units - 100) * 2.50
    elif units <= 500:
        bill = (100 * 1.50) + (100 * 2.50) + (units - 200) * 4.00
    else:
        bill = (100 * 1.50) + (100 * 2.50) + (300 * 4.00) + (units - 500) * 6.00
    return bill


def read_number(prompt, cast=float, minimum=0):
    while True:
        try:
            value = cast(input(prompt))
            if value < minimum:
                print(f"Value must be >= {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


n = read_number("Enter number of customers: ", int, 1)

for i in range(1, n + 1):
    print(f"\nCustomer {i}")
    name = input("Enter customer name: ")
    units = read_number("Enter units consumed: ", float, 0)
    bill = calculate_bill(units)
    print("Customer Name :", name)
    print("Units         :", units)
    print("Bill Amount   : Rs.", round(bill, 2))
