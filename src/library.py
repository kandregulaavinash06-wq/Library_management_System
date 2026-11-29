import json
from pathlib import Path
from datetime import datetime

from book import Book
from member import Member
from loan import Loan


class Library:
    def __init__(self):
        self.books = []
        self.members = []
        self.loans = []

        self.data_file = Path(__file__).parent.parent / "data.json"

    # Add a book
    def add_book(self, book):
        for existing in self.books:
            if existing.isbn == book.isbn:
                print("Book with this ISBN already exists.")
                return

        self.books.append(book)
        self.save_data()

    # Add a member
    def add_member(self, member):
        for existing in self.members:
            if existing.email == member.email:
                print("Member already registered.")
                return

        self.members.append(member)
        self.save_data()

    # List books
    def list_books(self):
        if not self.books:
            print("No books available.")
            return

        for book in self.books:
            book.display_info()
            print("-" * 30)

    # Search books
    def search_books(self, keyword):
        found = []

        for book in self.books:
            if (
                keyword.lower() in book.title.lower()
                or keyword.lower() in book.author.lower()
                or keyword.lower() in book.genre.lower()
                or keyword.lower() in book.isbn.lower()
            ):
                found.append(book)

        if not found:
            print("No books found.")
            return

        for book in found:
            book.display_info()
            print("-" * 30)

    # List members
    def list_members(self):
        if not self.members:
            print("No members registered.")
            return

        for member in self.members:
            member.display_info()
            print("-" * 30)

    # Borrow book
    def borrow_book(self, isbn, email):
        book = None
        member = None

        for b in self.books:
            if b.isbn == isbn:
                book = b
                break

        for m in self.members:
            if m.email == email:
                member = m
                break

        if book is None:
            print("Book not found.")
            return

        if member is None:
            print("Member not found.")
            return

        for loan in self.loans:
            if loan.book.isbn == isbn and loan.return_date is None:
                print("Book is already borrowed.")
                return

        loan = Loan(book, member)
        self.loans.append(loan)

        self.save_data()

        print(f"'{book.title}' borrowed successfully by {member.name}!")
        print(f"Due date: {loan.due_date.strftime('%Y-%m-%d')}")

    # Return book
    def return_book(self, isbn, email):
        for loan in self.loans:
            if (
                loan.book.isbn == isbn
                and loan.member.email == email
                and loan.return_date is None
            ):
                loan.mark_returned()
                self.save_data()

                print(f"'{loan.book.title}' returned successfully!")
                return

        print("No active loan found for this book and member.")

    # Borrowing history
    def borrowing_history(self, email):
        member = None

        for m in self.members:
            if m.email == email:
                member = m
                break

        if member is None:
            print("Member not found.")
            return

        history = [
            loan for loan in self.loans
            if loan.member.email == email
        ]

        if not history:
            print("No borrowing history found.")
            return

        for loan in history:
            print(f"Book: {loan.book.title}")
            print(f"Borrowed on: {loan.borrow_date.strftime('%Y-%m-%d')}")
            print(f"Due date: {loan.due_date.strftime('%Y-%m-%d')}")

            if loan.return_date:
                print(f"Returned on: {loan.return_date.strftime('%Y-%m-%d')}")
            else:
                print("Status: Currently borrowed")

            if loan.is_overdue():
                print("Status: OVERDUE")

            print("-" * 30)

    # Save data
    def save_data(self):
        data = {
            "books": [
                {
                    "title": book.title,
                    "author": book.author,
                    "genre": book.genre,
                    "isbn": book.isbn
                }
                for book in self.books
            ],

            "members": [
                {
                    "name": member.name,
                    "email": member.email
                }
                for member in self.members
            ],

            "loans": [
                {
                    "isbn": loan.book.isbn,
                    "email": loan.member.email,
                    "borrow_date": loan.borrow_date.isoformat(),
                    "due_date": loan.due_date.isoformat(),
                    "return_date": (
                        loan.return_date.isoformat()
                        if loan.return_date else None
                    )
                }
                for loan in self.loans
            ]
        }

        with open(self.data_file, "w") as file:
            json.dump(data, file, indent=4)

    # Load data
    def load_data(self):
        if not self.data_file.exists():
            print("No saved data found.")
            return

        with open(self.data_file, "r") as file:
            data = json.load(file)

        self.books = [
            Book(
                item["title"],
                item["author"],
                item["genre"],
                item["isbn"]
            )
            for item in data.get("books", [])
        ]

        self.members = [
            Member(item["name"], item["email"])
            for item in data.get("members", [])
        ]

        self.loans = []

        for item in data.get("loans", []):
            book = next(
                (b for b in self.books if b.isbn == item["isbn"]),
                None
            )

            member = next(
                (m for m in self.members if m.email == item["email"]),
                None
            )

            if book is None or member is None:
                continue

            loan = Loan(book, member)

            loan.borrow_date = datetime.fromisoformat(item["borrow_date"])
            loan.due_date = datetime.fromisoformat(item["due_date"])

            if item["return_date"]:
                loan.return_date = datetime.fromisoformat(item["return_date"])

            self.loans.append(loan)

        print("Library data loaded successfully.")