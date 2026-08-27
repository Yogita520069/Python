pin = 1234
balance = 5000


def check_balance():
    print("Your balance is:", balance)


def deposit():
    global balance

    amount = float(input("Enter amount to deposit: "))
    balance = balance + amount

    print("Amount deposited successfully!")
    print("New balance:", balance)


def withdraw():
    global balance

    amount = float(input("Enter amount to withdraw: "))

    if amount <= balance:
        balance = balance - amount
        print("Please collect your cash.")
        print("Remaining balance:", balance)
    else:
        print("Insufficient balance!")


# Login
user_pin = int(input("Enter your PIN: "))

if user_pin == pin:

    while True:
        print("\n----- ATM MENU -----")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            check_balance()

        elif choice == 2:
            deposit()

        elif choice == 3:
            withdraw()

        elif choice == 4:
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid choice!")

else:
    print("Wrong PIN!")