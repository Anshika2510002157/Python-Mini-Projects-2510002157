# Initial variables
balance = 0
# This list will store the transaction records
history = []

def show_balance():
    print("----------------------------")
    print("Current Balance: Rs " + str(balance))
    print("----------------------------")

def deposit_money(amount):
    global balance
    balance = balance + amount
    # Adding to statement
    history.append("Deposited: Rs " + str(amount))
    print("Successfully deposited Rs " + str(amount))

def withdraw_money(amount):
    global balance
    if amount > balance:
        print("ERROR: Insufficient funds!")
    else:
        balance = balance - amount
        # Adding to statement
        history.append("Withdrew: Rs " + str(amount))
        print("Successfully withdrawn Rs " + str(amount))

def show_statement():
    print("\n--- TRANSACTION RECORD ---")
    if len(history) == 0:
        print("No transactions yet.")
    else:
        for transaction in history:
            print("- " + transaction)
    print("--------------------------")