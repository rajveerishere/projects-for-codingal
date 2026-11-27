print("This is the discount splitter calculator")

while True:
    try:
        x = float(input("Enter the total cost: "))
        y = int(input("Enter the number of people splitting it: "))
        z = float(input("Enter the percentage of the discount: "))

        if x <= 0:
            print("Error: The total cost must be greater than 0.")
            continue
        if y <= 0:
            print("Error: The number of people must be greater than 0.")
            continue
        if z < 0 or z > 100:
            print("Error: The discount percentage must be between 0 and 100.")
            continue

        dc = x * (1 - z / 100)
        cpp = dc / y
        print(f"Original cost per person is {x / y:.2f}")
        print(f"Cost per person after discount is {cpp:.2f}")
        break

    except ValueError:
        print("Error: Please enter valid numbers.")

