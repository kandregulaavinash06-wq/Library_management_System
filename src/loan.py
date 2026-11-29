from datetime import datetime, timedelta
class Loan:
    def __init__(self, book, member):
        self.book = book
        self.member = member
        self.borrow_date = datetime.now()
        self.due_date = self.borrow_date + timedelta(days=14)
        self.return_date = None

    def mark_returned(self):
        self.return_date = datetime.now()

    def is_overdue(self):
        return datetime.now() > self.due_date and self.return_date is None
