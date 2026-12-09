# Using Modules concept
# Create a class to store book details (bid, name, price and author).
# Write a menu driven program with following options:
# a. Add Book
# b. Delete book by id
# c. Display all books
# d. Search book by id
# Use dictionary to store all information.

#from storebookdetails import storeBookDetails
#from managestore import manageStore

#class main:
#    while True:
#        print("1. Add Book")
#        print("2. Delete book by id")
#        print("3. Display all books")
#        print("4. Search book by id")
#        print("5. Exit")
#        choice = int(input("Enter your choice: "))
#        # manageStore = manageStore()
#        if choice == 1:
#            manageStore().addBook()
#        elif choice == 2:
#            manageStore().deleteBook()
#        
#        elif choice == 3:
#            manageStore().displayBooks()
#        
#        elif choice == 4:
#            manageStore().searchBook()
#        
#        elif choice == 5:
#            break
#        else:
#            print("Invalid choice! Please try again.")


#===============================================================

import tkinter as tk
from tkinter import ttk, messagebox
from managestore import manageStore


class LibraryApp:

    def __init__(self, root):
        self.root = root
        self.store = manageStore()

        self.root.title("BookHub | Library Management")
        self.root.geometry("1150x720")
        self.root.minsize(950, 600)
        self.root.configure(bg="#F4F6FA")

        self.setup_style()
        self.create_sidebar()
        self.create_main_area()
        self.show_dashboard()

    # ---------------- STYLING ----------------

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="#263449",
            rowheight=42,
            fieldbackground="white",
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#E9EEF5",
            foreground="#263449",
            font=("Segoe UI", 10, "bold"),
            padding=12
        )

        style.map(
            "Treeview",
            background=[("selected", "#DCEAFE")],
            foreground=[("selected", "#17243A")]
        )

    # ---------------- SIDEBAR ----------------

    def create_sidebar(self):

        sidebar = tk.Frame(
            self.root,
            bg="#17243A",
            width=235
        )

        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="📚 BookHub",
            bg="#17243A",
            fg="white",
            font=("Segoe UI", 23, "bold")
        ).pack(pady=(35, 5))

        tk.Label(
            sidebar,
            text="LIBRARY MANAGEMENT",
            bg="#17243A",
            fg="#94A3B8",
            font=("Segoe UI", 9, "bold")
        ).pack(pady=(0, 40))

        menu = [
            ("▦   Dashboard", self.show_dashboard),
            ("＋   Add Book", self.add_book),
            ("▤   All Books", self.show_all_books),
            ("⌕   Search Book", self.search_book),
            ("✕   Delete Book", self.delete_book)
        ]

        for text, command in menu:

            tk.Button(
                sidebar,
                text=text,
                command=command,
                bg="#17243A",
                fg="#DCE5F1",
                activebackground="#29415F",
                activeforeground="white",
                font=("Segoe UI", 11),
                anchor="w",
                relief="flat",
                bd=0,
                padx=22,
                pady=16,
                cursor="hand2"
            ).pack(fill="x", padx=10, pady=3)

        tk.Label(
            sidebar,
            text="PYTHON PROJECT",
            bg="#17243A",
            fg="#718198",
            font=("Segoe UI", 9, "bold")
        ).pack(side="bottom", pady=25)

    # ---------------- MAIN AREA ----------------

    def create_main_area(self):

        self.main = tk.Frame(
            self.root,
            bg="#F4F6FA"
        )

        self.main.pack(
            side="left",
            fill="both",
            expand=True
        )

    def clear_main(self):

        for widget in self.main.winfo_children():
            widget.destroy()

    def heading(self, title, subtitle):

        tk.Label(
            self.main,
            text=title,
            font=("Segoe UI", 25, "bold"),
            bg="#F4F6FA",
            fg="#17243A"
        ).pack(anchor="w", padx=35, pady=(30, 5))

        tk.Label(
            self.main,
            text=subtitle,
            font=("Segoe UI", 10),
            bg="#F4F6FA",
            fg="#7B8798"
        ).pack(anchor="w", padx=35, pady=(0, 25))

    # ---------------- DASHBOARD ----------------

    def create_card(self, parent, title, value):

        card = tk.Frame(
            parent,
            bg="white",
            highlightbackground="#E3E8EF",
            highlightthickness=1
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=8
        )

        tk.Label(
            card,
            text=title,
            bg="white",
            fg="#7B8798",
            font=("Segoe UI", 10)
        ).pack(anchor="w", padx=20, pady=(20, 8))

        tk.Label(
            card,
            text=str(value),
            bg="white",
            fg="#17243A",
            font=("Segoe UI", 25, "bold")
        ).pack(anchor="w", padx=20, pady=(0, 20))

    def show_dashboard(self):

        self.clear_main()

        self.heading(
            "Dashboard",
            "Welcome to your Library Management System"
        )

        books = self.store.books

        total_books = len(books)

        total_value = sum(
            book.getPrice() for book in books.values()
        )

        total_authors = len(set(
            book.getAuthor() for book in books.values()
        ))

        cards = tk.Frame(
            self.main,
            bg="#F4F6FA"
        )

        cards.pack(fill="x", padx=27)

        self.create_card(
            cards, "TOTAL BOOKS", total_books
        )

        self.create_card(
            cards, "TOTAL BOOK VALUE",
            f"₹ {total_value:.2f}"
        )

        self.create_card(
            cards, "TOTAL AUTHORS", total_authors
        )

        tk.Label(
            self.main,
            text="Recently Added Books",
            font=("Segoe UI", 16, "bold"),
            bg="#F4F6FA",
            fg="#17243A"
        ).pack(anchor="w", padx=35, pady=(35, 15))

        self.create_table(self.main)

    # ---------------- BOOK TABLE ----------------

    def create_table(self, parent):

        frame = tk.Frame(
            parent,
            bg="white"
        )

        frame.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=5
        )

        columns = ("bid", "name", "price", "author")

        table = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )

        table.heading("bid", text="BOOK ID")
        table.heading("name", text="BOOK NAME")
        table.heading("price", text="PRICE (₹)")
        table.heading("author", text="AUTHOR")

        table.column("bid", width=90, anchor="center")
        table.column("name", width=220)
        table.column("price", width=130, anchor="center")
        table.column("author", width=200)

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=table.yview
        )

        table.configure(yscrollcommand=scrollbar.set)

        table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for book in self.store.books.values():

            table.insert(
                "",
                "end",
                values=(
                    book.getBid(),
                    book.getName(),
                    f"{book.getPrice():.2f}",
                    book.getAuthor()
                )
            )

    def show_all_books(self):

        self.clear_main()

        self.heading(
            "All Books",
            "View all books available in your library"
        )

        self.create_table(self.main)

    # ---------------- FORM DESIGN ----------------

    def create_form(self, title, subtitle, fields, callback):

        self.clear_main()

        self.heading(title, subtitle)

        form = tk.Frame(
            self.main,
            bg="white",
            highlightbackground="#E3E8EF",
            highlightthickness=1
        )

        form.pack(
            fill="x",
            padx=35,
            pady=10
        )

        entries = {}

        for field in fields:

            tk.Label(
                form,
                text=field,
                bg="white",
                fg="#34445B",
                font=("Segoe UI", 10, "bold")
            ).pack(anchor="w", padx=25, pady=(15, 5))

            entry = tk.Entry(
                form,
                font=("Segoe UI", 11),
                relief="solid",
                bd=1,
                bg="#FAFBFD"
            )

            entry.pack(
                fill="x",
                padx=25,
                ipady=9
            )

            entries[field] = entry

        def submit():

            values = {
                key: entry.get().strip()
                for key, entry in entries.items()
            }

            if any(not value for value in values.values()):
                messagebox.showwarning(
                    "Missing Information",
                    "Please fill all fields!"
                )
                return

            callback(values)

        tk.Button(
            form,
            text="Submit",
            command=submit,
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            padx=30,
            pady=12,
            cursor="hand2"
        ).pack(anchor="w", padx=25, pady=25)

    # ---------------- ADD BOOK ----------------

    def add_book(self):

        def save_book(values):

            try:

                bid = values["Book ID"]
                price = float(values["Price"])

                if price < 0:
                    raise ValueError

                if bid in self.store.books:
                    messagebox.showerror(
                        "Duplicate ID",
                        "This Book ID already exists!"
                    )
                    return

                from storebookdetails import storeBookDetails

                book = storeBookDetails(
                    bid,
                    values["Book Name"],
                    price,
                    values["Author"]
                )

                self.store.books[bid] = book

                messagebox.showinfo(
                    "Success",
                    "Book added successfully!"
                )

                self.show_dashboard()

            except ValueError:

                messagebox.showerror(
                    "Invalid Input",
                    "Please enter a valid price."
                )

        self.create_form(
            "Add New Book",
            "Enter the details of your new book",
            ["Book ID", "Book Name", "Price", "Author"],
            save_book
        )

    # ---------------- SEARCH BOOK ----------------

    def search_book(self):

        self.clear_main()

        self.heading(
            "Search Book",
            "Find a book using its unique Book ID"
        )

        form = tk.Frame(
            self.main,
            bg="white"
        )

        form.pack(fill="x", padx=35, pady=10)

        tk.Label(
            form,
            text="Enter Book ID",
            bg="white",
            fg="#34445B",
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", padx=25, pady=(25, 8))

        entry = tk.Entry(
            form,
            font=("Segoe UI", 12),
            relief="solid",
            bd=1
        )

        entry.pack(fill="x", padx=25, ipady=10)

        result = tk.Label(
            form,
            text="",
            bg="white",
            fg="#17243A",
            font=("Segoe UI", 12),
            justify="left"
        )

        result.pack(anchor="w", padx=25, pady=20)

        def search():

            bid = entry.get().strip()

            if not bid:
                messagebox.showwarning(
                    "Required",
                    "Please enter Book ID."
                )
                return

            book = self.store.books.get(bid)

            if book:

                result.config(
                    text=(
                        f"Book ID     : {book.getBid()}\n"
                        f"Book Name   : {book.getName()}\n"
                        f"Price       : ₹{book.getPrice()}\n"
                        f"Author      : {book.getAuthor()}"
                    ),
                    fg="#15803D"
                )

            else:

                result.config(
                    text="Book not found!",
                    fg="#DC2626"
                )

        tk.Button(
            form,
            text="Search Book",
            command=search,
            bg="#2563EB",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            padx=25,
            pady=12,
            cursor="hand2"
        ).pack(anchor="w", padx=25, pady=(0, 25))

    # ---------------- DELETE BOOK ----------------

    def delete_book(self):

        def delete(values):

            bid = values["Book ID"]

            if bid in self.store.books:

                confirm = messagebox.askyesno(
                    "Confirm Delete",
                    f"Are you sure you want to delete Book ID {bid}?"
                )

                if confirm:

                    del self.store.books[bid]

                    messagebox.showinfo(
                        "Deleted",
                        "Book deleted successfully!"
                    )

                    self.show_dashboard()

            else:

                messagebox.showerror(
                    "Not Found",
                    "Book ID does not exist!"
                )

        self.create_form(
            "Delete Book",
            "Enter the ID of the book you want to remove",
            ["Book ID"],
            delete
        )


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    root = tk.Tk()

    app = LibraryApp(root)

    root.mainloop()
