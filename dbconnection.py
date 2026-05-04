import mysql.connector
con = mysql.connector.connect(
    host="localhost",
    user="root",
    database="library_db",
    password="10000coders"
)
print(con)
cur = con.cursor()
