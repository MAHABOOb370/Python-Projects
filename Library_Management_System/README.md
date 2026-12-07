
# Library Management System (LMS)

## Project Description

The Library Management System is a Python-based application developed to manage library book records efficiently.

It helps librarians manage available books, issue books to students, return books, add new books, and view issued book details.

This project uses Python Object-Oriented Programming (OOP), file handling, and built-in Python modules to manage library operations.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- File Handling
- OS Module
- Datetime Module
- Lists and Dictionaries
- Exception Handling

## Project Modules

### 1. Display Books
Displays all available books in the library.

### 2. Issue Books
Allows students to borrow books from the library. It also displays the issue date and student name.

### 3. Return Books
Allows students to return previously issued books and displays the return date.

### 4. Add Books
Allows the librarian to add new books to the library.

### 5. Display Issued Books
Displays all currently issued books along with the names of students who borrowed them.

## Project Structure

```text
LibraryManagementSystem/
│
├── main.py
├── books.txt
└── README.md
```

## Python Concepts Used

- Classes and Objects
- Constructors (`__init__`)
- Instance Variables
- Methods
- Lists
- Dictionaries
- Conditional Statements
- Loops
- File Handling (`open`, `read`, `write`)
- Exception Handling (`try-except`)
- OS Module
- Datetime Module

## Installation and Execution

### Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

### Step 2: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 3: Navigate to the Project Folder

```bash
cd LibraryManagementSystem
```

### Step 4: Run the Application

```bash
python main.py
```

## Sample Output

```text
========== LIBRARY MANAGEMENT SYSTEM ==========

1. Display Books
2. Issue Books
3. Return Books
4. Add Books
5. Display Issued Books
6. Exit

Enter your choice: 1

Available Books:
1. Python
2. Java
3. HTML
4. CSS
5. JavaScript
```

## Data Storage

The application uses a text file (`books.txt`) to store available book details.

Issued book information is maintained using a Python dictionary during program execution.

Note: Issued book records are not permanently stored in the current version.

## Future Enhancements

- Integrate MySQL or SQLite database.
- Add student registration and login.
- Store issued book records permanently.
- Add book search functionality.
- Implement book return deadlines and fine calculation.
- Develop a graphical user interface.

## Author

Mulla Mahaboob Basha

GitHub: https://github.com/MAHABOOb370

## License

This project is created for educational and learning purposes.
