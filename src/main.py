from library import Library
def display_menu():
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. List Books")
    print("2. Search Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. View Borrowing History")
    print("6. Exit")


library = Library()
library.load_data()

while True:
    display_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        library.list_books()

    elif choice == "2":
        keyword = input("Enter title, author, genre or ISBN: ")
        library.search_books(keyword)

    elif choice == "3":
        isbn = input("Enter book ISBN: ")
        email = input("Enter member email: ")
        library.borrow_book(isbn, email)

    elif choice == "4":
        isbn = input("Enter book ISBN: ")
        email = input("Enter member email: ")
        library.return_book(isbn, email)

    elif choice == "5":
        email = input("Enter member email: ")
        library.borrowing_history(email)

    elif choice == "6":
        print("Exiting Library Management System...")
        break

    else:
        print("Invalid choice! Please try again.")
