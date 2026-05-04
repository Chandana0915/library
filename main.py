from book import Book
from libraryuser import LibraryUser

while True:
    print("--- LIBRARY SYSTEM ---")
    print("1. Add Book")
    print("2. Search Book")
    print("3. view Available Books")
    print("4. Student Registration")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        title = input("Title: ")
        author = input("Author: ")
        Book.add_book(title, author)

    elif ch == 2:
        title = input("Enter Book Name: ")
        Book.search_book(title)

    elif ch == 3:
        Book.view_books()

    elif ch == 4:
        name = input("Name: ")
        phone = input("Phone: ")
        LibraryUser.register(name, phone)

    elif ch == 5:
        phone = input("Enter Ph-one: ")
        sid = LibraryUser.get_student_id(phone)

        bid = int(input("Book ID: "))
        issue_date = input("Issue Date (YYYY-MM-DD): ")
        return_date = input("Return Date (YYYY-MM-DD): ")

        LibraryUser.issue_book(sid, bid, issue_date, return_date)
    

    elif ch == 6:
        iid = int(input("Issue ID: "))
        late = int(input("Late Days: "))
        LibraryUser.return_book(iid, late)

    elif ch == 7:
        break