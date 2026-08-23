print('Name:Md.Mahfuzur Rahman\n ID:25203090')
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True 
    def borrow_book(self):
        if self.available:
            self.available = False
            print(self.title, "has been borrowed.")
        else:
            print(self.title, "is not available.")
    def return_book(self):
        if not self.available:
            self.available = True
            print(self.title, "has been returned.")
        else:
            print(self.title, "is already in the library.")
    def display_info(self):
        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)
        if self.available:
            print("Status: Available")
        else:
            print("Status: Borrowed")
        print("--------------------------")
book1 = Book(101, "Python Basics", "John Smith")
book2 = Book(102, "Data Structures", "Alice Brown")
book3 = Book(103, "Machine Learning", "David Lee")
book1.display_info()
book2.display_info()
book3.display_info()
book1.borrow_book()
book1.borrow_book()
book1.return_book()
print()
book1.display_info()