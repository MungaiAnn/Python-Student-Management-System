import mysql.connector

connection = mysql.connector.connect (
    host="localhost",
    user="root",
    password="",
    database="student_management"
)
print("Connected to Mysql successfully!")

connection.close()