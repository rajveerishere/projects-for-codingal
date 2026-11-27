print("This is the discount splitter calculator")

while True:
    try:
        x = float(input("Enter the total cost: "))
        z = float(input("Enter the percentage of the discount: "))
        y = int(input("Enter the number of people splitting it: "))

        if x <= 0:
            print("Error: The total cost must be greater than 0.")
            continue
        if z < 0 or z > 100:
            print("Error: The discount percentage must be between 0 and 100.")
            continue

        dc = x * (1 - z / 100)
        cpp = dc / y

        print(f"Total after discount is {dc:.2f}")
        print(f"Cost per person after discount is {cpp:.2f}")
        break

    except ValueError:
        print("Error: Please enter valid numbers.")
    except ZeroDivisionError:
        print("Error: The number of people cannot be 0.")
    finally:
        print("Calculation attempt completed.\n")


