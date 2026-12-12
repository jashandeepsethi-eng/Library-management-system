class Book:
    def __init__(self, book_id, title, author, category, year, rating):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.year = year
        self.rating =float(rating)
        self.Is_Available=True
class Members:
    def __init__(self, student_id,name,semester,branch):
        self.student_id = student_id
        self.name = name
        self.semester = semester
        self.branch = branch
