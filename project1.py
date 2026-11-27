print("This is the parking ticket helper\n1 lot = 50$")

def askmoney():
    lots = int(input("How many lots of parking do you want? "))
    return lots * 50

def bill(amount):
    print(f"Your total is ${amount}")

def change_and_bill(bill_amount):
    x = int(input("Enter the number of 10$ coins you want to pay: "))
    y = int(input("Enter the number of 5$ coins you want to pay: "))
    z = int(input("Enter the number of 1$ coins you want to pay: "))
    totalamount = x * 10 + y * 5 + z
    
    if totalamount > bill_amount:
        change = totalamount - bill_amount
        print(f"Your change is ${change}")
        return x, y, z, change
    elif totalamount < bill_amount:
        short = bill_amount - totalamount
        print(f"You need to give ${short} more")
        return x, y, z, 0
    else:
        print("You have given the right amount!")
        return x, y, z, 0

# --- Running the program at the end ---
total_bill = askmoney()
bill(total_bill)
print()

x_paid, y_paid, z_paid, change_amount = change_and_bill(total_bill)

print("====    ====    ====    ====    ====    ====")
print("    ~~~~    ~~~~    ~~~~    ~~~~    ~~~~    ~~~~")
print("SUMMARY OF THE PURCHASE")
print(f"Your bill = ${total_bill}")
print(f"10$ coins you paid = {x_paid}")
print(f"5$ coins you paid = {y_paid}")
print(f"1$ coins you paid = {z_paid}")
print(f"Your change = ${change_amount}")

