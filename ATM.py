balance = 10000

if input("Enter PIN: ") != "1234":
    print("Wrong PIN")
else:
    while True:
        print("\n1. Check Balance  2. Deposit  3. Withdraw  4. Exit")
        choice = input("Choose: ")

        if choice == "1":
            print("Balance:", balance)
        elif choice == "2":
            amount = int(input("Amount: "))
            if amount > 0:
                balance += amount
                print("Deposited")
            else:
                print("Invalid amount")
        elif choice == "3":
            amount = int(input("Amount: "))
            if 0 < amount <= balance:
                balance -= amount
                print("Collect your cash")
            else:
                print("Invalid amount or low balance")
        elif choice == "4":
            print("Thank you")
            break
        else:
            print("Invalid choice")
