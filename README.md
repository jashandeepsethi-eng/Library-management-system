Intelligent Library Book Recommendation and Management System

A Python-based library management system built with Object-Oriented Programming. It handles everyday library operations (books, borrowing, returns, overdue tracking) and adds a rule-based recommendation engine and analytics on top.

Phase 1 project — Graphic Era Deemed to be University

✨ Features

* Book Management – add, update, delete and view books
* Search & Sort – linear and binary search, with sorting by title, author or category
* Borrow & Return – issue and return books with availability tracking
* Overdue Tracking – detects late returns using datetime and calculates fines
* Rule-Based Recommendation – suggests books based on category, author and borrowing history
* File Handling – persistent storage using CSV and JSON
* Exception Handling – safe handling of invalid input, missing files and corrupt data

🛠️ Tech Stack

Area	Tools
Language	Python 3.x
Paradigm	Object-Oriented Programming
Libraries	csv, json, datetime

📁 Project Structure

library-system/
├── book_management.py      # Add / update / delete / view books
├── search_sort.py          # Linear & binary search, sorting
├── borrow_return.py        # Issue and return books
├── overdue.py              # Overdue detection and fines
├── recommendation.py       # Rule-based recommendations
├── file_handler.py         # CSV / JSON read & write
├── exceptions.py           # Custom exceptions and error handling
├── main.py                 # Entry point (menu-driven)
├── data/
│   ├── books_db.json
│   └── members_db.json
└── README.md

Adjust file names to match your actual repository.

🚀 Getting Started

Prerequisites

* Python 3.8 or higher
* pip

Installation

# Clone the repository
git clone https://https://github.com/jashandeepsethi-eng/Library-management-system.git
cd Library-management-system

# create a virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate


Run
python main.py

🧠 How the Recommendation Works

The system uses simple, transparent rules rather than a trained model:

1. Look at the categories and authors of books the member has borrowed
2. Rank unborrowed books that match those categories or authors
3. Prefer books that are currently available
4. Return the top matches

📊 Analytics

* Most borrowed books
* Category-wise distribution
* Overdue trends

Charts are generated with Matplotlib.

🔮 Future Scope

* Machine-learning-based recommendations
* GUI or web interface
* Database backend (SQLite / MySQL)
* Email reminders for due dates

📄 License

This project is for academic purposes.
