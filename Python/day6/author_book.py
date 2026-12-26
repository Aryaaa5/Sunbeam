class Author:
    def __init__(self, name):
        self.name = name
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    def display(self):
        print("Book Title:", self.title)
        print("Author Name:", self.author.name)
a = Author("J.K. Rowling")
b = Book("Harry Potter", a)
b.display()