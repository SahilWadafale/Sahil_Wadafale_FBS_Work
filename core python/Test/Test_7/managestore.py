
from storebookdetails import storeBookDetails

class manageStore:
    books = {}
    def addBook(self):
            bid = input("Enter book id: ")
            name = input("Enter book name: ")
            price = float(input("Enter book price: "))
            author = input("Enter book author: ")
            book = storeBookDetails(bid, name, price, author)
            self.books[bid] = book
    def deleteBook(self):
        bid = input("Enter book id to delete: ")
        if bid in self.books:
            del self.books[bid]
            print("Book deleted successfully!")
        else:
            print("Book not found!")
    def displayBooks(self):
        if not self.books:
            print("No books available.")
        else:
            for bid, book in self.books.items():
                print(f"ID: {book.getBid()}, Name: {book.getName()}, Price: {book.getPrice()}, Author: {book.getAuthor()}")
    def searchBook(self):
        bid = input("Enter book id to search: ")
        if bid in self.books:
            book = self.books[bid]
            print(f"ID: {book.getBid()}, Name: {book.getName()}, Price: {book.getPrice()}, Author: {book.getAuthor()}")
        else:
            print("Book not found!")