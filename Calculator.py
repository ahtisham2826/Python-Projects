while True:
    print("\n1. Add  2. Subtract  3. Multiply  4. Divide  5. Exit")
    choice = input("Choose: ")

    if choice == "5":
        print("Thank you")
        break
    if choice not in ("1", "2", "3", "4"):
        print("Invalid choice")
        continue

    a = float(input("First number: "))
    b = float(input("Second number: "))

    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif b == 0:
        print("Cannot divide by zero")
    else:
        print("Result:", a / b)
