import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ketgee18",
    port=3306,
    database="gradehub"
)

cur=conn.cursor()

name=input("Enter Name: ")

cur.execute(
    "SELECT * FROM students WHERE name LIKE %s",
    ("%" + name + "%",)
)

records=cur.fetchall()

if not records:
    print("not found")
else:
    for row in records:
        print(row)

cur.close()
conn.close()
