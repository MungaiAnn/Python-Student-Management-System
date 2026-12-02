import mysql.connector

connection = mysql.connector.connect(
       host="localhost",
       user="root",
       password="",
       database="student_management"
)

cursor = connection.cursor()
class Student:
    def __init__(self, name,course):
        self.name = name
        self.course = course

    def display(self):
        print(f"Name: {self.name}")
        print(f"Course: {self.course}")

students = []

while True:
            print("\n===== STUDENT MANAGEMENT SYSTEM =====")
            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Delete student")
            print("5. Count students")
            print("6. Update student")
            print("7. Save students to file")
            print("8. Load students")
            print("9. Exit")

            choice = input("Enter your choice:")

            if choice == "1":
                  name = input("Enter student name:")
                  course = input("Enter student course:")

                  try:
                         sql = """
                         INSERT INTO students (name, course)
                         VALUES (%s, %s)
                         """
                         values = (name, course)

                         cursor.execute(sql, values)
                         connection.commit()

                         print("Account created successfully!")

                  except mysql.connector.IntegrityError:
                         print("An account with that number already exists.")

            elif choice == "2":
                  cursor.execute(
                         "SELECT name, course FROM students"
                  )

                  records = cursor.fetchall()

                  if not records:
                         print("No accounts found.")
                  else:
                         print("\n============== ACCOUNT LIST ==============")
                         for record in records:
                                print("Name:", record[0])
                                print("Course:", record[1])
                                print("-" * 30)

            elif choice == "3":
                  search_name = input("Enter student name to search:")

                  cursor.execute(
                         "SELECT name, course FROM students WHERE name = %s", (search_name,)
                  )

                  record = cursor.fetchone()

                  if record:
                         print("\nStudent Found:")
                         print("Name:", record[0])
                         print("Course:", record[1])
                  else:
                         print("Account not found.")

            elif choice == "4":
                  delete_name = input("Enter student name to delete:")

                  cursor.execute(
                         "SELECT name, course From students WHERE name = %s", (delete_name,)
                  )

                  record = cursor.fetchone()

                  if record is None:
                         print("Account not found.")
                  else:
                         print("\nAccount Found")
                         print("Name:", record[0])
                         print("Course:", record[1])

                         confirm = input("Are you sure you want to delete this account? (yes/no):").strip().lower()

                         if confirm == "yes":
                                cursor.execute(
                                      "DELETE FROM students WHERE name = %s", (delete_name,)
                                )
                                connection.commit()
                                print("Account deleted successfully!")
                         else:
                                print("Account deletion cancelled.")

            elif choice == "5":
                  cursor.execute("SELECT COUNT(*) FROM students")
                  result = cursor.fetchone()

                  print(f"Total  students: {result[0]}")

            elif choice == "6":
                  update_name = input("Enter student name to update:")

                  cursor.execute(
                         "SELECT name, course FROM students WHERE name = %s", (update_name,)
                  )

                  record = cursor.fetchone()

                  if record is None:
                         print("Account not found.")
                  else:
                         new_course = input("Enter new course to update:").strip()

                         if not new_course:
                                print("Course cannot be empty.")
                         else:
                                cursor.execute(
                                       "UPDATE students SET course = %s WHERE name = %s",(new_course, update_name)
                                )
                                connection.commit()

                                print("\nStudent updated successfully!")
                                print("\nUpdated Student Details:")
                                print("Name:", record[0])
                                print("Course:", new_course)

            elif choice == "7":
                   print("Students are saved automatically in MySQL.")

            elif choice == "8":
                   print("Accounts are retrieved directly from MySQL.")
                   
            elif choice == "9":
                   cursor.close()
                   connection.close()
                   print("Thank you for using Student Management System!")
                   break
            else:
                   print("Invalid choice. Please try again.")
