import atm_logic

while True:
    print("\n===== ATM SYSTEM =====")
    print("1. Display Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Statement")
    print("5. Exit")
    
    choice = input("\nEnter your choice: ")

    if choice == "1":
        atm_logic.show_balance()
        
    elif choice == "2":
        amount = float(input("Enter amount to deposit: "))
        atm_logic.deposit_money(amount)
        
    elif choice == "3":
        amount = float(input("Enter amount to withdraw: "))
        atm_logic.withdraw_money(amount)
        
    elif choice == "4":
        atm_logic.show_statement()
        
    elif choice == "5":
        print("Thank you for using our ATM. Goodbye!")
        break
        
    else:
        print("Invalid choice! Please try again.")