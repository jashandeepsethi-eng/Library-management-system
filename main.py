import datetime
import sys

# Structured imports pulling explicitly from your multi-file blueprint layout
from design import Book, Members
from mange import Library
from due import Duedate
from borrowreturn import BorrowReturn
from recomend import RecommendationEngine
from searchsort import Find
from fileh import LibraryFileHandler
from exeh import LibraryValidator


def main():
    
    library = Library()
    finder = Find()
    transaction_manager = BorrowReturn()
    recommender = RecommendationEngine(library)
    
    
    file_handler = LibraryFileHandler(book_file="books_db.json", member_file="members_db.json")

    print("[System Boot] Ingesting localized JSON storage tracking matrix indices...")
    file_handler.load_data(library)
    
   
    active_due_dates = {}

    print("\n* Operational Core Active. Type 'stop' at main menus to exit safely *")

    
    while True:
       
        print("          INTELLIGENT LIBRARY SYSTEM CONTROLLER          ")
        
        print(" 1. Book Catalog Operations (Add / Update / Delete/Print Members)")
        print(" 2. Search & Sort Catalog (Linear vs Binary Performance)")
        print(" 3. Transaction Matrix Desk (Circulation Borrow / Return)")
        print(" 4. Personal Member Recommendation Dashboard")
        print(" 5. Commit Memory States & Normal Shutdown")
        print(" (Type 'stop' at any primary index select to securely exit system)")
      
        
        main_choice = input("Enter option index or command: ").strip().lower()

       
        if main_choice == "stop":
            print("\n[Shutdown Code Executed] 'stop' keyword caught. Syncing databases...")
            file_handler.save_data(library)
            print("System framework arrays saved. Execution thread dropped cleanly.")
            sys.exit(0)

        
        match main_choice:
            case "1":
                print("\n>>> Sub-Console: Catalog & Member Database Operations")
                print(" a. Register New Book Entry")
                print(" b. Alter Existing Book Framework")
                print(" c. Delete Book Profile Entry")
                print(" d. Print Entire Registered Members Directory")  # <-- New Option Added
                sub_choice = input("Select sub-action index (a/b/c/d) or type 'stop': ").strip().lower()
                
                if sub_choice == "stop":
                    continue
                
                match sub_choice:
                    case "a":
                        bid = input("Enter Unique Book ID key: ").strip()
                        title = input("Enter Book Title String: ").strip()
                        author = input("Enter Author Full Name: ").strip()
                        cat = input("Enter Genre / Subject Category: ").strip()
                        year = LibraryValidator.get_validated_year("Enter 4-Digit Publication Year: ")
                        rating = LibraryValidator.get_validated_rating("Enter Core Review Rating Score (0.0-5.0): ")
                        library.add_book(bid, title, author, cat, year, rating)
                    case "b":
                        bid = input("Enter targeted Book ID reference to update: ").strip()
                        library.update_book(bid, validator=LibraryValidator)
                    case "c":
                        bid = input("Enter target Book ID for deletion: ").strip()
                        library.delete_book(bid)
                    case "d":
                        library.print_all_members()  
                    case _:
                        print("[System Error] Unknown command layout pattern match.")


            case "2":
                print(" a. Run Linear Field Match Engine (Multi-Filter Check)")
                print(" b. Run Optimized Binary Match Engine (O(log n) ID Lookup)")
                print(" c. Print Complete Library Catalog Array (Sorted via Lambda Keys)")
                sub_choice = input("Select sub-action index (a/b/c) or type 'stop': ").strip().lower()
                
                if sub_choice == "stop":
                    continue
                
                match sub_choice:
                    case "a":
                        print("Provide exact string target sequence configurations:")
                        bid = input("Filter Book ID: ").strip()
                        t = input("Filter Title: ").strip()
                        a = input("Filter Author: ").strip()
                        c = input("Filter Category: ").strip()
                        
                       
                        finder.find_book_linear(library.books, bid, t, a, c)
                    case "b":
                        bid = input("Provide explicit key identifier target Book ID: ").strip()
                        finder.find_book_binary(library.books, bid)
                    case "c":
                    
                        sorted_catalog = finder.sort_books_by_id(library.books)
                        print("\n--- System Catalog Status Report (Sorted List Representation) ---")
                        if not sorted_catalog:
                            print("No records located in initialized tracking arrays.")
                        for b in sorted_catalog:
                            avail_status = "Available on Shelves" if b.Is_Available else "Issued out / Checked away"
                            print(f"[{b.book_id}] '{b.title}' by {b.author} | Genre: {b.category} | Rating: {b.rating} | Status: {avail_status}")
                        
                    case _:
                        print("[System Error] Unknown command layout pattern match.")

            case "3":
                print("\n>>> Sub-Console: Circulation Register & Overdue Tracking")
                print(" a. Generate Outbound Circulation Ticket (Borrow)")
                print(" b. Process Inbound Settlement Ticket (Return)")
                sub_choice = input("Select sub-action index (a/b) or type 'stop': ").strip().lower()
                
                if sub_choice == "stop":
                    continue
                
                
                if not library.members:
                    print("[System Alert] Member profiles unpopulated. Seeding mock student registration framework 'S101'.")
                    library.add_member("S101", "Jashandeep Singh Sethi", "Semester 5", "CSE")

                student_id = input("Enter Student Identification Code: ").strip()
                book_id = input("Enter Book System Inventory Token: ").strip()
                
               
                target_mem = next((m for m in library.members if m.student_id == student_id), None)
                target_bk = next((b for b in library.books if b.book_id == book_id), None)
                
                if not target_mem or not target_bk:
                    print("[Operation Blocked] Verification parameter mismatch. Asset ID or User ID non-existent.")
                    continue

                match sub_choice:
                    case "a":
                        due_stamp = transaction_manager.borrow_book(target_bk, target_mem)
                        if due_stamp:
                            active_due_dates[book_id] = Duedate(due_stamp)
                    case "b":
                       
                        time_tracker = active_due_dates.get(book_id, Duedate(datetime.date.today()))
                        transaction_manager.return_book(target_bk, target_mem)
                        if book_id in active_due_dates:
                            del active_due_dates[book_id]
                    case _:
                        print("[System Error] Unknown command layout pattern match.")

            case "4":
                if not library.members:
                    print("[Validation Refusal] No active profiles logged to generate pattern recommendation tables.")
                    continue
                uid = input("Enter target Student ID to generate recommendation matrices: ").strip()
                recommender.recommend_books(uid, transaction_manager, top_n=3)

            case "5":
                print("\n[System Sync] Pushing active memory map data frameworks down to disk logs...")
                file_handler.save_data(library)
                print("Data blocks written securely. Application entering down state thread. Goodbye.")
                break

            case _:
                print("[Menu Invalidation] Input choice pointer fell outside accessible switch margins.")


if __name__ == "__main__":
    main()