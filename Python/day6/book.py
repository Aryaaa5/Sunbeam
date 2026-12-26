class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    def display(self):
        print("Book Title:", self.title)
        print("Author:", self.author)
b = Book("Harry Potter", "J.K. Rowling")
b.display()