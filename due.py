class Duedate:
    def __init__(self, due_date):
        self.due_date = due_date

    def over_due(self, date_returned, book, member):
        if self.due_date is None:
            print("Due date not set.")
            return

        if date_returned > self.due_date:
            overdue_days = (date_returned - self.due_date).days
            fine = overdue_days * 100  
            print(f"Book '{book.title}' is overdue by {overdue_days} days. Fine: ₹{fine}.")
        else:
            print(f"Book '{book.title}' returned on time. No fine.")