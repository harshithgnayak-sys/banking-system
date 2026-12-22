pin = "1234"
tries = 0

while tries < 3:
    entered = input("Enter PIN: ")
    if entered == pin:
        print("Login successful")
        break
    else:
        tries = tries + 1
        print("Wrong PIN")

if tries == 3:
    print("Card blocked")
    exit()

balance = 0

while True:
    print("\n1. Deposit  2. Withdraw  3. Balance  4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        amount = int(input("Amount: "))
        if amount > 0:
            balance = balance + amount
        else:
            print("Enter more than 0")
    elif choice == "2":
        amount = int(input("Amount: "))
        if amount <= 0:
            print("Enter more than 0")
        elif amount > balance:
            print("Not enough money")
        else:
            balance = balance - amount
    elif choice == "3":
        print("Balance:", balance)
    elif choice == "4":
        break
    else:
        print("Wrong choice")
      balance = 0

while True:
    print("\n1. Deposit  2. Withdraw  3. Balance  4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        amount = int(input("Amount: "))
        if amount > 0:
            balance = balance + amount
        else:
            print("Enter more than 0")
    elif choice == "2":
        amount = int(input("Amount: "))
        if amount <= 0:
            print("Enter more than 0")
        elif amount > balance:
            print("Not enough money")
        else:
            balance = balance - amount
    elif choice == "3":
        print("Balance:", balance)
    elif choice == "4":
        break
    else:
        print("Wrong choice")
