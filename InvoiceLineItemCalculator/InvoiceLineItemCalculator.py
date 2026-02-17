## Stefon Harris
## CIS261
## Invoice Line Item Calculator

print("the Invoice Line Item Calculator\n")

choice = "y"

# while loop to continue until user enters n
while choice.lower() == "y":

    # function to get valid price
    while True:
        try:
            price = float(input("Enter price: "))
            break
        except ValueError:
            print("Invalid decimal number. Please try again.")

    # function to get valid quantity
    while True:
        try:
            quantity = int(input("Enter quantity: "))
            break
        except ValueError:
            print("Invalid integer. Please try again.")

    # calculate total
    total = price * quantity

    # display results formatted to 2 decimal places
    print()
    print(f"PRICE:    {price:.2f}")
    print(f"QUANTITY:    {quantity}")
    print(f"TOTAL:    {total:.2f}")
    print()

    # ask user to continue
    choice = input("Enter another line item? (y/n): ")
    print()

print("Bye!")

