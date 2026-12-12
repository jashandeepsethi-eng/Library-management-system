from design import Book
from design import Members
class Library:
    def __init__(self):
        self.books = []
        self.members = []
    def add_book(self, book_id, title, author, category, year, rating):
        new_book = Book(book_id, title, author, category, year, rating)
        self.books.append(new_book)
        print(f"Book '{title}' added successfully.")
    def delete_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                self.books.remove(book)
                print(f"Book '{book.title}' deleted successfully.")
                return
        print(f"Book with ID '{book_id}' not found.")
    def update_book(self, book_id, validator=None):
        for book in self.books:
            if book.book_id == book_id:
                print(f"Updating book '{book.title}'")
                book.title = input("Enter title: ")
                book.author = input("Enter author: ")
                book.category = input("Enter category: ")
                
                # Check if main.py provided an exception handling validator
                if validator:
                    book.year = validator.get_validated_year("Enter year (YYYY): ")
                    book.rating = validator.get_validated_rating("Enter rating (0-5): ")
                else:
                    # Fallback if no validator tool was injected
                    book.year = input("Enter year: ")
                    book.rating = float(input("Enter rating: "))
                    
                print(f"Book '{book.title}' updated successfully.")
                return
        print(f"Book with ID '{book_id}' not found.")

    def add_member(self,student_id,name,semester,branch):
        new_student = Members(student_id,name,semester,branch)
        self.members.append(new_student)
    def delete_member(self, student_id):
        for member in self.members:
            if member.student_id == student_id:
                self.members.remove(member)
                print(f"Member '{member.name}' deleted successfully.")
                return
        print(f"Member with ID '{student_id}' not found.")
    def print_all_members(self):
        print("\n--- Current Registered Library Members Directory ---")
        if not self.members:
            print("No student records populated inside system structures.")
            return
        for member in self.members:
            print(f"Student ID: {member.student_id} | Name: {member.name} | {member.semester} | Branch: {member.branch}")

    
