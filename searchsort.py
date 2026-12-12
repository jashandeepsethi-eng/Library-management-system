import time

class Find:
    """Handles Linear Search, Binary Search, and Lambda Sorting on object catalogs."""
    
    def find_book_linear(self, book_list, book_id, title, author, category):
        st = time.perf_counter()
        found = False

        for book in book_list:
            if (book.book_id == book_id and book.title == title and 
                book.author == author and book.category == category):
                print(f"Book ID: {book_id} | Title: '{title}' found in system.")
                found = True
                break
                
        if not found:
            print("Book not found in database.")
            
        et = time.perf_counter()
        print(f"Linear Search Execution time = {(et - st):.6f} seconds")

    def find_book_binary(self, book_list, book_id):
        st = time.perf_counter()
        
    
        sorted_list = sorted(book_list, key=lambda x: x.book_id)
        
        low = 0
        high = len(sorted_list) - 1
        found_book = None
        
        while low <= high:
            mid = (low + high) // 2  
            current = sorted_list[mid].book_id
            
            if current == book_id:
                found_book = sorted_list[mid]
                break
            elif current < book_id:
                low = mid + 1
            else:
                high = mid - 1
                
        if found_book:
            print(f"Book ID: {book_id} found! Title: '{found_book.title}'")
        else:
            print(f"Book ID: {book_id} not found.")
            
        et = time.perf_counter()
        print(f"Binary Search Execution time = {(et - st):.6f} seconds")
        return found_book

    def sort_books_by_id(self, book_list):    
    
        return sorted(book_list, key=lambda x: x.book_id)