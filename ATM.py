Balance = 25000
Correct_PIN = 1234
Attempts = 0

# PIN Verification
while Attempts < 3:
    PIN = int(input("Enter your PIN: "))

    if PIN == Correct_PIN:
        print("PIN Correct! Welcome to ATM.")
        break
    else:
        Attempts += 1
        Remaining = 3 - Attempts

        if Remaining > 0:
            print(f"Wrong PIN! {Remaining} attempts remaining.")
        else:
            print("Your card has been blocked!")

if Attempts == 3:
    print("Transaction Terminated.")

else:
    # Money Withdrawal
    while True:
        Amount = int(input("Enter withdrawal amount: "))

        if Amount == 0:
            print("Transaction Cancelled.")
            break

        elif Amount % 500 != 0:
            print("Please enter an amount in multiples of 500.")

        elif Amount > 20000:
            print("You can withdraw a maximum of Tk. 20,000 at a time.")

        elif Amount > Balance:
            print("Insufficient balance in your account.")

        else:
            # Note Calculation
            Note_1000 = Amount // 1000
            Remaining_Amount = Amount % 1000
            Note_500 = Remaining_Amount // 500

            Balance = Balance - Amount

            # Receipt
         
            print(f"Withdrawn Amount: Tk. {Amount}")
            print(f"Tk. 1000 Notes: {Note_1000}")
            print(f"Tk. 500 Notes: {Note_500}")
            print(f"Remaining Balance: Tk. {Balance}")
            

            # Another Transaction
            Again = input("Would you like to make another transaction? (y/n): ").lower()

            if Again == "y":
                continue
            else:
                print("Thank you for using our ATM!")
                break