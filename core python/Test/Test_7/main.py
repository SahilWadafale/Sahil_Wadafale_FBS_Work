# Using Modules concept
# Create a class to store book details (bid, name, price and author).
# Write a menu driven program with following options:
# a. Add Book
# b. Delete book by id
# c. Display all books
# d. Search book by id
# Use dictionary to store all information.

from storebookdetails import storeBookDetails
from managestore import manageStore

class main:
    while True:
        print("1. Add Book")
        print("2. Delete book by id")
        print("3. Display all books")
        print("4. Search book by id")
        print("5. Exit")
        choice = int(input("Enter your choice: "))
        # manageStore = manageStore()
        if choice == 1:
            manageStore().addBook()
        elif choice == 2:
            manageStore().deleteBook()
        
        elif choice == 3:
            manageStore().displayBooks()
        
        elif choice == 4:
            manageStore().searchBook()
        
        elif choice == 5:
            break
        else:
            print("Invalid choice! Please try again.")