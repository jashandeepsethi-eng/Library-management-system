import json
import os
from design import Book, Members 
class LibraryFileHandler:
    
    def __init__(self, book_file="books_db.json", member_file="members_db.json"):
        self.book_file = book_file
        self.member_file = member_file

    def save_data(self, library_instance):
       
        try:
            books_data = [
                {
                    "book_id": b.book_id, "title": b.title, "author": b.author,
                    "category": b.category, "year": b.year, "rating": b.rating,
                    "is_available": b.Is_Available
                } for b in library_instance.books
            ]
            
            members_data = [
                {
                    "student_id": m.student_id, "name": m.name,
                    "semester": m.semester, "branch": m.branch
                } for m in library_instance.members
            ]

            with open(self.book_file, 'w', encoding='utf-8') as bf:
                json.dump(books_data, bf, indent=4)
            with open(self.member_file, 'w', encoding='utf-8') as mf:
                json.dump(members_data, mf, indent=4)
                
            print("[System Info] Critical data frameworks stored successfully.")
            
        except IOError as e:
            print(f"[Critical Error] Failed to write data structures to disk: {e}")

    def load_data(self, library_instance):
      
        library_instance.books = []
        library_instance.members = []

       
        if os.path.exists(self.book_file):
            try:
                with open(self.book_file, 'r', encoding='utf-8') as bf:
                    data = json.load(bf)
                    for item in data:
                        book_obj = Book(
                            item["book_id"], item["title"], item["author"],
                            item["category"], item["year"], item["rating"]
                        )
                        book_obj.Is_Available = item.get("is_available", True)
                        library_instance.books.append(book_obj)
            except (json.JSONDecodeError, KeyError) as e:
                print(f"[Corrupted File Warning] Book data schema is corrupt. Starting clean. Error: {e}")
            except PermissionError:
                print("[Access Denied] Missing read access privileges for book data paths.")
        else:
            print("[System Warning] Book record file missing. Creating blank catalog mapping database baseline.")

      
        if os.path.exists(self.member_file):
            try:
                with open(self.member_file, 'r', encoding='utf-8') as mf:
                    data = json.load(mf)
                    for item in data:
                        member_obj = Members(
                            item["student_id"], item["name"], item["semester"], item["branch"]
                        )
                        library_instance.members.append(member_obj)
            except (json.JSONDecodeError, KeyError) as e:
                print(f"[Corrupted File Warning] Member data schema is corrupt. Error: {e}")
        else:
            print("[System Warning] Member record file missing. Creating blank member database baseline.")