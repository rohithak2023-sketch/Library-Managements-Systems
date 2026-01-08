# Library-Managements-Systems

class Library:
    def __inint__(self):
        set.books = []

    def add_books(self, book_name):
        self.books.append(book_name)
        print("Book added successfully")

    def display_books(self):
        if not self.books:
        print("No books available")
    else:
        print("Books in Library:")
        for book in self.books:
            print(books)