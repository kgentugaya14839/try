import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user= "root",
    password= "Ketgee18",
    port=3306,
    database="gradehub"
)

cur = conn.cursor()

name=input("Enter Name: ")
grade= input("Enter Grade: ")

cur.execute(
    "INSERT INTO students (name, grade) VALUES (%s, %s)",
    (name, grade)
)

conn.commit()

print("Student added succesfully!")

cur.close()
conn.close()