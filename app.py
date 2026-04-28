import mysql.connector
from datetime import date

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="nikkk8767",
    database="hotel_db1"
)

cursor = db.cursor()

def add_customer():
    name = input("Enter name: ")
    phone = input("Enter phone: ")

    cursor.execute(
        "INSERT INTO customers (name, phone) VALUES (%s, %s)",
        (name, phone)
    )
    db.commit()
    print("Customer added!")

def show_rooms():
    cursor.execute("SELECT * FROM rooms WHERE status='Available'")
    for row in cursor.fetchall():
        print(row)

def book_room():
    cid = int(input("Enter customer ID: "))
    rid = int(input("Enter room ID: "))

    today = date.today()

    cursor.execute(
        "INSERT INTO bookings (customer_id, room_id, check_in) VALUES (%s, %s, %s)",
        (cid, rid, today)
    )

    db.commit()
    print("Room booked! (trigger updated status)")

def checkout():
    rid = int(input("Enter room ID: "))

    cursor.execute("SELECT price FROM rooms WHERE id=%s", (rid,))
    price = cursor.fetchone()[0]

    days = int(input("Enter days stayed: "))
    total = price * days

    cursor.execute("DELETE FROM bookings WHERE room_id=%s", (rid,))
    db.commit()

    print(f"Total bill: ₹{total}")

while True:
    print("\n1. Add Customer")
    print("2. Show Available Rooms")
    print("3. Book Room")
    print("4. Checkout")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        add_customer()
    elif choice == '2':
        show_rooms()
    elif choice == '3':
        book_room()
    elif choice == '4':
        checkout()
    elif choice == '5':
        break
    else:
        print("Invalid choice")