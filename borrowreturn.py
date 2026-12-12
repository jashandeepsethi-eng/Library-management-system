from datetime import date, datetime , timedelta

from due import Duedate
class BorrowReturn:
    def __init__(self):
        self.borrowed_books = []
        self.history=set()
        self.due_date=None
    def borrow_book(self, book, member):
        if book in self.borrowed_books:
            print(f"Book '{book.title}' is already borrowed.")
        else:
            self.borrowed_books.append(book)
            print(f"Book '{book.title}' borrowed by {member.name}.")
            date_borrowed = date.today()
            due_date= date_borrowed + timedelta(days=14)
            print(f"Due date for returning the book is {due_date}.")
            self.history.add(book.title)
            return due_date


    def return_book(self, book, member):
        if self.due_date is None:
            self.due_date = Duedate(datetime.now().date())

        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            date_returned = date.today()
            k=self.due_date.over_due(date_returned, book, member)
            print(f"Book '{book.title}' returned by {member.name} on {date_returned}.")
        else:
            print(f"Book '{book.title}' was not borrowed.")  