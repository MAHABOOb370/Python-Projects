
import os
import datetime


class LMS:
    """
    Library Management System

    1. Display Books
    2. Issue Books
    3. Return Books
    4. Add Books
    5. Display Issued Books
    """

    def __init__(self, list_of_books, library_name):

        self.list_of_books = list_of_books
        self.library_name = library_name
        self.books_dict = {}

        # Check whether books.txt exists
        if not os.path.exists(self.list_of_books):

            print("Books file does not exist. Creating file...")

            with open(self.list_of_books, "w") as bk:
                bk.write(
                    "Python\n"
                    "Java\n"
                    "HTML\n"
                    "CSS\n"
                    "JavaScript\n"
                    "SQL\n"
                    "Django\n"
                    "React\n"
                )

        # Read books from file
        with open(self.list_of_books, "r") as bk:

            self.books_list = [
                book.strip()
                for book in bk.readlines()
                if book.strip()
            ]

        # If file exists but is empty, add default books
        if not self.books_list:

            self.books_list = [
                "Python",
                "Java",
                "HTML",
                "CSS",
                "JavaScript",
                "SQL",
                "Django",
                "React"
            ]

            self.save_books()

    # Save available books into file
    def save_books(self):

        with open(self.list_of_books, "w") as bk:

            for book in self.books_list:
                bk.write(book + "\n")

    # Display Books
    def display_books(self):

        print("\nAvailable Books:")

        if not self.books_list:

            print("No books available")

        else:

            for index, book in enumerate(self.books_list, start=1):
                print(index, ".", book)

    # Add Books
    def add_books(self, book):

        if book.lower() in [b.lower() for b in self.books_list]:

            print("Book already exists!")

        else:

            self.books_list.append(book)

            self.save_books()

            print("Book added successfully!")

    # Issue Books
    def issue_books(self, book, student):

        if book in self.books_list:

            self.books_list.remove(book)

            self.books_dict[book] = student

            print("\nBook issued successfully!")

            print("Book:", book)
            print("Student:", student)

            print(
                "Issue Date:",
                datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            )

            self.save_books()

        else:

            print("Book is not available!")

    # Return Books
    def return_books(self, book):

        if book in self.books_dict:

            self.books_list.append(book)

            del self.books_dict[book]

            print("\nBook returned successfully!")

            print(
                "Return Date:",
                datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            )

            self.save_books()

        else:

            print("This book was not issued!")

    # Display Issued Books
    def display_issued_books(self):

        print("\nIssued Books:")

        if not self.books_dict:

            print("No books are currently issued")

        else:

            for book, student in self.books_dict.items():

                print("Book:", book, "| Student:", student)


# Get current working directory
print("Current Directory:", os.getcwd())

# Create library object
library = LMS("books.txt", "ABC Library")

print("\nWelcome to", library.library_name)

print("Books File Location:", os.path.abspath("books.txt"))

# Main Menu
while True:

    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")

    print("1. Display Books")
    print("2. Add Books")
    print("3. Issue Books")
    print("4. Return Books")
    print("5. Display Issued Books")
    print("6. Exit")

    try:

        choice = int(input("\nEnter your choice: "))

        if choice == 1:

            library.display_books()

        elif choice == 2:

            book = input("Enter book name: ").strip()

            if book:

                library.add_books(book)

            else:

                print("Book name cannot be empty!")

        elif choice == 3:

            book = input("Enter book name: ").strip()
            student = input("Enter student name: ").strip()

            if book and student:

                library.issue_books(book, student)

            else:

                print("Book and student names are required!")

        elif choice == 4:

            book = input("Enter book name: ").strip()

            library.return_books(book)

        elif choice == 5:

            library.display_issued_books()

        elif choice == 6:

            print("\nThank you for using", library.library_name)

            break

        else:

            print("Invalid choice! Please select 1 to 6.")

    except ValueError:

        print("Please enter a valid number!")

    except Exception as e:

        print("An error occurred:", e)
