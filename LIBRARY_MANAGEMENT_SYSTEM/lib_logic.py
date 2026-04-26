# Original list of books
books = ["Python", "Physics", "Maths"]

# Dictionary for records: {Book: [Student Name, Days Allotted]}
books_issued = {}

def add_books():
    name = input("Enter the name of the new book: ")
    books.append(name)
    print("SUCCESS: " + name + " has been added to the shelf.")

def show_books():
    print("----------------------------")
    if len(books) == 0:
        print("The bookshelf is empty.")
    else:
        print("Available Books:")
        for b in books:
            print("- " + b)
    print("----------------------------")

def issue_book_logic(book_name, student_name, days):
    if book_name in books:
        books.remove(book_name)
        books_issued[book_name] = [student_name, days]
        print("SUCCESS: Book issued to " + student_name)
        
        print("\n--- NOTICE ---")
        print("Return within " + str(days) + " days.")
        print("Late charges: 1st week 10Rs/day, 2nd week 20Rs/day, 3rd week 60Rs/day")
    else:
        print("ERROR: Book not found in shelf.")

def return_book_logic(book_name, actual_days):
    if book_name in books_issued:
        data = books_issued[book_name]
        student = data[0]
        allowed = data[1]
        
        fine = 0
        if actual_days > allowed:
            extra = actual_days - allowed
            if extra <= 7:
                fine = extra * 10
            elif extra <= 14:
                fine = extra * 20
            else:
                fine = extra * 60
        
        del books_issued[book_name]
        books.append(book_name)
        
        print("Book returned by: " + student)
        if fine > 0:
            print("LATE RETURN! Total Fine: Rs " + str(fine))
        else:
            print("Returned on time. No fine.")
    else:
        print("ERROR: This book was not issued.")