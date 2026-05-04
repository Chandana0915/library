from dbconnection import con, cur

class Book:

    def add_book(self, title, author):
        query = """
        INSERT INTO books(title, author, status)
        VALUES (%s, %s, 'Available')
        """
        cur.execute(query, (title, author))
        con.commit()
        print("Book Added Successfully")

    def search_book( title):
        query = """
        SELECT * FROM books WHERE title LIKE %s
        """
        cur.execute(query, ('%' + title + '%',))
        data = cur.fetchall()

        if data:
            for i in data:
                print(i)
        else:
            print("Book Not Found")

    def view_books():
        query = """
        SELECT * FROM books WHERE status='Available'
        """
        cur.execute(query)
        data = cur.fetchall()

        if data:
            for i in data:
                print(i)
        else:
            print("No Available Books")
# book = Book()
