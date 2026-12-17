import mysql.connector

conn= mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ketgee18",
    port=3306,
    database="gradehub"
)

conn.close()