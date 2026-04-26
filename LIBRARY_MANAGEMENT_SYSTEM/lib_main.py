import lib_logic

while True:
    print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
    print("1. Add Books")
    print("2. Show Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")
    
    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        lib_logic.add_books()

    elif choice == "2":
        lib_logic.show_books()

    elif choice == "3":
        b_name = input("Enter Book Name: ")
        s_name = input("Enter Student Name: ")
        days = int(input("Issue for how many days? "))
        lib_logic.issue_book_logic(b_name, s_name, days)

    elif choice == "4":
        b_name = input("Enter Book Name to return: ")
        days_passed = int(input("How many days has it actually been? "))
        lib_logic.return_book_logic(b_name, days_passed)

    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice, please try again.")