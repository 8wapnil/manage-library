import mysql.connector

def library_menu():
    print("LIBRARY MANAGEMENT SYSTEM")
    print("1. Book Management")
    print("2. Member Management")
    print("3. Issue/Return Book")
    print("4. Exit")
    choice = input("Enter choice: ")
    return choice

def book_management(cursor, db):
    while True:
        print("BOOK MANAGEMENT")
        print("1. Add Book")
        print("2. View Books")
        print("3. Back")
        c = input("Enter choice: ")
        if c == '1':
            title = input("Enter book title: ")
            author = input("Enter author: ")
            cursor.execute("INSERT INTO books (title, author, status) VALUES (%s, %s, 'Available')", (title, author))
            db.commit()
            print("Book added.")
        elif c == '2':
            cursor.execute("SELECT * FROM books")
            for x in cursor.fetchall():
                print(x)
        elif c == '3':
            break

def member_management(cursor, db):
    while True:
        print("MEMBER MANAGEMENT")
        print("1. Add Member")
        print("2. View Members")
        print("3. Back")
        c = input("Enter choice: ")
        if c == '1':
            name = input("Enter member name: ")
            phone = input("Enter phone: ")
            cursor.execute("INSERT INTO members (name, phone) VALUES (%s, %s)", (name, phone))
            db.commit()
            print("Member added.")
        elif c == '2':
            cursor.execute("SELECT * FROM members")
            for x in cursor.fetchall():
                print(x)
        elif c == '3':
            break

def transaction_management(cursor, db):
    while True:
        print("TRANSACTIONS")
        print("1. Issue Book")
        print("2. Return Book")
        print("3. Back")
        c = input("Enter choice: ")
        if c == '1':
            bid = input("Enter Book ID: ")
            mid = input("Enter Member ID: ")
            cursor.execute("UPDATE books SET status='Issued' WHERE book_id=%s", (bid,))
            cursor.execute("INSERT INTO issue_history (book_id, member_id, issue_date) VALUES (%s, %s, CURDATE())", (bid, mid))
            db.commit()
            print("Book issued.")
        elif c == '2':
            bid = input("Enter Book ID: ")
            cursor.execute("UPDATE books SET status='Available' WHERE book_id=%s", (bid,))
            cursor.execute("UPDATE issue_history SET return_date=CURDATE() WHERE book_id=%s AND return_date IS NULL", (bid,))
            db.commit()
            print("Book returned.")
        elif c == '3':
            break

db = mysql.connector.connect(host="localhost", user="root", password="password", database="library_db")
cursor = db.cursor()

while True:
    ch = library_menu()
    if ch == '1':
        book_management(cursor, db)
    elif ch == '2':
        member_management(cursor, db)
    elif ch == '3':
        transaction_management(cursor, db)
    elif ch == '4':
        break
