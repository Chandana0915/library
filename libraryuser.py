from dbconnection import cur, con

class LibraryUser:

   
    def register( name, phone):
        query = """
        INSERT INTO students(name, phone)
        VALUES (%s, %s)
        """
        cur.execute(query, (name, phone))
        con.commit()
        print("Student Registered")

    def get_student_id( phone):
        query = """
        SELECT student_id FROM students WHERE phone=%s
        """
        cur.execute(query, (phone,))
        return cur.fetchone()

    
    def issue_book( student_id, book_id, issue_date, return_date):
        query = """
        INSERT INTO issued_books(student_id, book_id, issue_date, return_date, fine)
        VALUES (%s, %s, %s, %s, 0)
        """
        cur.execute(query, (student_id, book_id, issue_date, return_date))

        cur.execute(
            "UPDATE books SET status='Issued' WHERE book_id=%s",
            (book_id,)
        )

        con.commit()
        print("Book Issued Successfully")

    
    def return_book( issue_id, late_days):
        fine = late_days * 5

        cur.execute(
            "UPDATE issued_books SET fine=%s WHERE issue_id=%s",
            (fine, issue_id)
        )

        cur.execute(
            "SELECT book_id FROM issued_books WHERE issue_id=%s",
            (issue_id,)
        )

        book = cur.fetchone()

        if book:
            cur.execute(
                "UPDATE books SET status='Available' WHERE book_id=%s",
                (book[0],)
            )
            con.commit()

            print("Book Returned")
            print("Fine =", fine)

        else:
            print("Invalid Issue ID")
# LibraryUser()
