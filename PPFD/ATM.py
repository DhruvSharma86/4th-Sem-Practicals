uPin = "1254"
input("Welcome to the You Bank ATM\nPlease Insert your Card and Press Enter...")

while True:
    try:
        action = int(input("\nPlease Enter what you want to do?\n1) Withdraw\n2) Change Pin\n3) Exit\n> "))

        if action == 1:
            amountInput = int(input("\nEnter the amount or press the number to quick withdraw:\n1) 500\n2) 1000\n3) 5000\n> "))
            if amountInput < 0:
                print("Please insert the value from the option or a real value")
                continue
            elif amountInput == 1:
                amount = 500
            elif amountInput == 2:
                amount = 1000
            elif amountInput == 3:
                amount = 5000
            else:
                amount = amountInput

            attempt = 0
            while attempt < 3:
                enterPin = input("\nEnter your PIN (Warning: only 3 attempts are given): ")
                if enterPin == uPin:
                    finalConfirm = input(f"Press Enter to confirm withdrawing Rs. {amount} (or type anything to cancel): ")
                    if finalConfirm == "":
                        print(f"You have successfully withdrawn Rs. {amount}.")
                    else:
                        print("You terminated the transaction. Please retry.")
                    break
                else:
                    attempt += 1
                    if attempt >= 3:
                        print("Card is blocked. Please contact the Bank.")
                        exit()
                    print(f"Incorrect PIN. You have {3 - attempt} attempt(s) left.")

        elif action == 2:
            oPin = input("\nPlease enter your current PIN: ")
            if oPin == uPin:
                nPin = input("Please enter your new PIN: ")
                uPin = nPin
                print("PIN changed successfully!")
            else:
                print("Your PIN is incorrect. Please retry.")

        elif action == 3:
            print("Thank you for using You Bank ATM. Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2, or 3.")

    except ValueError:
        print("Please input valid numbers only.")
