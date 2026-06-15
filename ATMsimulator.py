

pin = 123
balance = 0
withdraw = 0
deposit = 0
attempts = 0
transfer = 0
acc = []
bank = []



while True:
    user_pin = int(input("Enter PIN: "))
    if user_pin == pin:
        print("_____________________")
        print("Welcome To The ATM!")
        print("____________________")
        print("____MENU____")
        print("1.Check Balance")
        print("2.Withdraw Money")
        print("3.Deposit Money")
        print("4.Transfer Money")
        print("5.Exit")
        choice = int(input("choose an option: "))
        if choice == 1:
            print(f"Your balance is ${balance}")

        elif choice == 2:
            print("______________________________________")
            withdraw = int(input("Enter the amount you want to withdraw: "))
            if withdraw > balance:
                print("You don't have enough money,please check your balance.")
            elif withdraw > 1000:
                balance -= withdraw
                print("Withdrawal successful!")
                receipt = input("Would you like a receipt for this transaction? (Y/N): ").upper()
                if receipt == "Y":
                    print("____________________")
                    print("Transaction Receipt!")
                    print("____________________")
                    print(f"Withdrawal Amount: ${withdraw}")
                    print(f"Balance: ${balance}")
                else:
                    print("Thank you for using this ATM")


            else:
                print("Invalid withdrawal amount.")

        elif choice == 3:
            print("_______________________________________")
            deposit = int(input("Enter the amount you want to deposit: "))
            if deposit > 1000:
                balance += deposit
                print("Processing...")
                print("Deposit successful!")
                receipt = input("Would you like a receipt for this transaction? (Y/N): ").upper()
                if receipt == "Y":
                    print("____________________")
                    print("Transaction Receipt!")
                    print("____________________")
                    print(f"Deposit Amount: ${deposit}")
                    print(f"Balance: ${balance}")
                else:
                    print("Thank you for using this ATM")
            else:
                print("Invalid deposit amount.")
        elif choice == 4:
            print("_______________________________________")
            transfer = int(input("Enter the amount you want to transfer: "))
            if transfer > 1000:
                balance -= transfer
                acc_ = input("Enter the account you want to transfer to: ")
                acc.append(acc_)
                if acc_ in acc and len(acc_) == 10:
                    print("______________________________________________")
                else:
                    print("Invalid  account number.")

                bank_ = input("Enter the bank you want to transfer to: ")
                bank.append(bank_)
                if bank_ in bank:
                        print("_________________")
                        print("Transfer successful!")
                else:
                        print("Invalid bank.")
                receipt = input("Would you like a receipt for this transaction? (Y/N): ").upper()
                if receipt == "Y":
                    print("____________________")
                    print("Transaction Receipt!")
                    print("____________________")
                    print(f"Bank Name: {bank_}")
                    print(f"Account Number: {acc_}")
                    print(f"Transfer Amount: ${transfer}")
                    print(f"Balance: ${balance}")
                else:
                    print("Thank you for using this ATM")

            else:
                print("Invalid transfer amount.")

        elif choice == 5:
            print("Thank you for using our ATM")
            break




    else:
        attempts += 1
        print("Invalid PIN!")
        if attempts == 3:
            print("Thank you for using our ATM")
            break