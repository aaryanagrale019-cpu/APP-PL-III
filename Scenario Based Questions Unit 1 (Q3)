class Book:
    def __init__(self, book_id, title, author, price):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.price = price

    def category(self):
        if self.price >= 1000:
            return "Premium"
        else:
            return "Standard"

    def display(self):
        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)
        print("Category:", self.category())
        print("------------------------")


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):
        for book in self.books:
            book.display()


library = Library()

b1 = Book(101, "Python Programming", "Guido", 1200)
b2 = Book(102, "Java Programming", "James", 800)
b3 = Book(103, "Data Science", "John", 1500)
b4 = Book(104, "C Programming", "Dennis", 500)

library.add_book(b1)
library.add_book(b2)
library.add_book(b3)
library.add_book(b4)

library.display_books()
