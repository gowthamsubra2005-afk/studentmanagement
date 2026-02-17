Python 3.13.7 (v3.13.7:bcee1c32211, Aug 14 2025, 19:10:51) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
>>> import csv
... import pandas as pd
... from datetime import date
... import os
... 
... students_file = "students.csv"
... attendance_file = "attendance.csv"
... 
... # ====== LOGIN SYSTEM ======
... users = {
...     "teacher": "teach123",
...     "admin": "admin123"
... }
... 
... def login():
...     username = input("Enter username (teacher/admin/student_roll): ")
...     password = input("Enter password: ")
...     
...     # Teacher / Admin login
...     if username in users and users[username] == password:
...         print(f"✅ Login successful! Welcome, {username}.")
...         return username
...     
...     # Student login
...     try:
...         with open(students_file, "r", newline="", encoding="utf-8") as file:
...             reader = csv.reader(file)
...             for row in reader:
...                 if row and row[0] == username and row[5] == password:  # roll & password match
...                     print(f"✅ Login successful! Welcome, {row[1]} (Student).")
...                     return ("student", row[0], row[1])
...     except FileNotFoundError:
...         pass
...     
...     print("❌ Invalid login. Try again.")
...     return None
... 
... 
... # ====== CORE FUNCTIONS ======
... def add_student():
...     roll = input("Enter Roll Number: ")
...     name = input("Enter Student Name: ")
...     email = input("Enter Email: ")
...     phone = input("Enter Phone: ")
...     section = input("Enter Class/Section: ")
...     password = input("Set a password for student login: ")
...     
...     try:
...         # Ensure file exists, if not create with headers
...         file_exists = os.path.isfile(students_file)
...         with open(students_file, "a", newline="", encoding="utf-8") as file:
...             writer = csv.writer(file)
...             if not file_exists:  # first time → add header
...                 writer.writerow(["Roll", "Name", "Email", "Phone", "Section", "Password"])
...             writer.writerow([roll, name, email, phone, section, password])
...         print(f"✅ Student {name} added successfully!")
...     except PermissionError:
...         print("❌ ERROR: 'students.csv' is open in another program. Please close it and try again.")
... 
... 
... def load_students():
...     students = []
...     try:
...         with open(students_file, "r", newline="", encoding="utf-8") as file:
...             reader = csv.reader(file)
...             next(reader, None)  # skip header
            for row in reader:
                if row:
                    students.append(f"{row[0]} - {row[1]}")
    except FileNotFoundError:
        print("⚠️ No students found. Please add students first.")
    return students
SyntaxError: multiple statements found while compiling a single statement

================================================================================ RESTART: /Users/gowthams/stdmanagement.py ===============================================================================
Enter username (teacher/admin/student_roll): teacher
Enter password: password
❌ Invalid login.
Enter username (teacher/admin/student_roll): teacher
Enter password: teacher123
❌ Invalid login.
Enter username (teacher/admin/student_roll): teacher
Enter password: teach123

✅ Login successful! Welcome, teacher.

--- STAFF MENU ---
1. Add Student
2. View Students
3. Mark Attendance
4. View Attendance
5. Logout
Enter choice: 1
Enter Roll Number: RA2331241010058
Enter Student Name: Gowtham S
Enter Email: gs7110@gmail.com
Enter Phone: 8838441796
Enter Class/Section: BCA/A
Set Password: Subra@123
✅ Student added successfully!

--- STAFF MENU ---
1. Add Student
2. View Students
3. Mark Attendance
4. View Attendance
5. Logout
Enter choice: 5
Enter username (teacher/admin/student_roll): admin
Enter password: admin123

✅ Login successful! Welcome, admin.

--- STAFF MENU ---
1. Add Student
2. View Students
3. Mark Attendance
4. View Attendance
5. Logout
Enter choice: 5
Enter username (teacher/admin/student_roll): student_roll
Enter password: Subra@123
❌ Invalid login.
Enter username (teacher/admin/student_roll): RA2331241010058
Enter password: Subra@123

✅ Login successful! Welcome, Gowtham S (Student).

--- STUDENT MENU ---
1. View My Attendance
2. Logout
