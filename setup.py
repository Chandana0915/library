from dbconnection import con, cur

class LibrarySetup:
    def __init__(self):
        # Books Table
        books_table = """
        CREATE TABLE IF NOT EXISTS books(
            book_id INT PRIMARY KEY AUTO_INCREMENT,
            title VARCHAR(50) NOT NULL,
            author VARCHAR(50) NOT NULL,
            status VARCHAR(10) NOT NULL
        )
        """
        cur.execute(books_table)

        # Students Table
        students_table = """
        CREATE TABLE IF NOT EXISTS students(
            student_id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(50) NOT NULL,
            phone VARCHAR(15) UNIQUE
        )
        """
        cur.execute(students_table)

        # Issued_Books Table
        issued_table = """
        CREATE TABLE IF NOT EXISTS issued_books(
            issue_id INT PRIMARY KEY AUTO_INCREMENT,
            student_id INT,
            book_id INT,
            issue_date DATE,
            return_date DATE,
            fine DECIMAL(10,2),
            FOREIGN KEY (student_id) REFERENCES students(student_id),
            FOREIGN KEY (book_id) REFERENCES books(book_id)
        )
        """
        cur.execute(issued_table)

        con.commit()
        print("Tables Created Successfully")
LibrarySetup()