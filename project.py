print("=== Grocery Billing Queue ===\n")

lpi = 0
mpi = 0
hpi = 0
cs = 0
ts = 0
nc = "yes"

while nc == "yes":
    cn = input("Enter customer name: ")
    while True:
        try:
            ic = int(input("Hello " + cn + "! How many items are you buying? "))
            if ic > 0:
                break
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Please enter a whole number.")

    print("\nBilling items for " + cn + ":")
    ct = 0
    itemno = 1

    while itemno <= ic:
        item_name = input("Enter item name: ")
        while True:
            try:
                p = int(input("Enter item price: "))
                q = int(input("Enter quantity: "))
                if p > 0 and q > 0:
                    break
                print("Price and quantity must both be greater than zero.")
            except ValueError:
                print("Please enter whole numbers for price and quantity.")

        item_total = p * q
        print("  " + item_name + ": " + str(q) + " x " + str(p) + " = " + str(item_total))
        ct = ct + item_total

        if p < 50:
            lpi = lpi + q
        elif p <= 100:
            mpi = mpi + q
        else:
            hpi = hpi + q

        itemno = itemno + 1

    cs = cs + 1
    ts = ts + ct
    print("\nTotal bill for " + cn + ": " + str(ct))
    print("Billing complete!\n")
    nc = input("Next customer? (yes/no): ").strip().lower()

print("\n=== Grocery Category Report ===")
if lpi > 0:
    print("Low price items: " + str(lpi) + " " + "*" * lpi)
if mpi > 0:
    print("Medium price items: " + str(mpi) + " " + "*" * mpi)
if hpi > 0:
    print("High price items: " + str(hpi) + " " + "*" * hpi)

print("\nCustomers served: " + str(cs))
print("Total sales: " + str(ts))
print("Grocery billing closed. Goodbye!")