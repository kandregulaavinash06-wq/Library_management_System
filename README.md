# Library Management System

A console-based Library Management System built using Python and Object-Oriented Programming (OOP). The application allows users to manage books and members, borrow and return books, search the library catalog, and view borrowing history. Data is stored persistently using JSON.

## Features

- **List Books:** Display all books in the library catalog.
- **Search Books:** Search books by title, author, genre, or ISBN.
- **Borrow Books:** Borrow books using a book ISBN and member email.
- **Return Books:** Return borrowed books.
- **Borrowing History:** View borrowing records, due dates, return dates, and overdue status.
- **Data Persistence:** Save and load books, members, and loan records using JSON.
- **Overdue Tracking:** Identify overdue books.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- JSON
- `datetime`
- `pathlib`

## Project Structure

```text
LibraryManagementSystem/
│
├── src/
│   ├── main.py
│   ├── book.py
│   ├── member.py
│   ├── loan.py
│   └── library.py
│
├── data.json
└── README.md
```

## Class Overview

### Book
Represents a book in the library and stores:
- Title
- Author
- Genre
- ISBN

### Member
Represents a registered library member and stores:
- Name
- Email

### Loan
Tracks borrowing details:
- Book
- Member
- Borrow date
- Due date
- Return date
- Overdue status

### Library
Manages the library system:
- Books and members
- Borrowing and returning
- Book searching
- Borrowing history
- JSON data storage and retrieval

## How to Run

Run the program using Python:

```bash
python main.py
```

## Data Storage

The application uses `data.json` to store:

- Book information
- Member information
- Loan records

The data is loaded when the application starts and saved when library data changes, allowing data to persist across program executions.


