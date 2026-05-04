import mysql.connector
from datetime import datetime

# Database connection
con = mysql.connector.connect(
    host='localhost',
    user='root',
    password='sit1234',
    database='items'
)
cur = con.cursor()

# Initialize database and tables
cur.execute("CREATE DATABASE IF NOT EXISTS items")
cur.execute("USE items")
cur.execute("""
    CREATE TABLE IF NOT EXISTS cs (
        sno INT PRIMARY KEY,
        products VARCHAR(20),
        cost INT
    )
""")
cur.execute("""
    CREATE TABLE IF NOT EXISTS worker (
        sno INT PRIMARY KEY,
        name VARCHAR(20),
        salary INT
    )
""")
cur.execute("""
    CREATE TABLE IF NOT EXISTS vip (
        sno INT PRIMARY KEY,
        varieties VARCHAR(20)
""")

# Insert initial data
def initialize_table(table, data):
    cur.execute(f"SELECT * FROM {table}")
    if not cur.fetchall():
        for item in data:
            cur.execute(f"INSERT INTO {table} VALUES (%s, %s, %s)" if table == 'cs' or table == 'worker' else f"INSERT INTO {table} VALUES (%s, %s)",
                        item)
        con.commit()

initialize_table('cs', [
    (1, 'Cake', 50), (2, 'Pastry', 20), (3, 'Milk', 60),
    (4, 'Butter', 20), (5, 'Cheese', 30)
])
initialize_table('vip', [
    (1, 'Vanilla'), (2, 'Chocolate'),
    (3, 'Strawberry'), (4, 'Butter Scotch')
])
initialize_table('worker', [
    (1, 'Mukesh', 123456), (2, 'Zaid', 1234),
    (3, 'Abdul', 23456), (4, 'Sanket', 8796)
])

# Helper functions
def display_table(table):
    cur.execute(f"SELECT * FROM {table}")
    results = cur.fetchall()
    print(f"\n{'SNo':<5}{'Product/Variety/Worker':<20}{'Cost/Salary':<10}")
    for row in results:
        print(f"{row[0]:<5}{row[1]:<20}{row[2] if len(row) > 2 else '':<10}")

def handle_transaction(name, phone, product, quantity, variety=None):
    cur.execute("SELECT cost FROM cs WHERE products = %s", (product,))
    cost = cur.fetchone()[0]
    total = cost * quantity
    
    print("\n" + "▄" * 50)
    print("YOUR BILL")
    print(f"Customer Name: {name}")
    print(f"Contact: {phone}")
    if variety:
        print(f"Product: {variety} {product}")
    else:
        print(f"Product: {product}")
    print(f"Quantity: {quantity}")
    print(f"Total Amount: ₹{total}")
    print(f"Date: {datetime.now()}")
    print("▀" * 50 + "\n")

# Main program
print("""
███████╗ █████╗ ██╗  ██╗███████╗██████╗ ██╗   ██╗
██╔════╝██╔══██╗██║ ██╔╝██╔════╝██╔══██╗╚██╗ ██╔╝
█████╗  ███████║█████╔╝ █████╗  ██████╔╝ ╚████╔╝ 
██╔══╝  ██╔══██║██╔═██╗ ██╔══╝  ██╔══██╗  ╚██╔╝  
███████╗██║  ██║██║  ██╗███████╗██║  ██║   ██║   
╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝   ╚═╝   
""")

while True:
    print("\nMain Menu:")
    print("1. Admin Login")
    print("2. Customer Interface")
    print("3. Exit")
    choice = input("Enter choice: ")

    if choice == '3':
        print("Thank you for using our system!")
        break

    elif choice == '1':
        if input("Admin Password: ") != 'sit1234':
            print("Invalid credentials!")
            continue
            
        while True:
            print("\nAdmin Dashboard:")
            print("1. Add Product")
            print("2. View Products")
            print("3. Update Prices")
            print("4. Add Cake Variety")
            print("5. Manage Staff")
            print("6. View Staff")
            print("7. Update Salaries")
            print("8. Return to Main Menu")
            
            admin_choice = input("Enter choice: ")
            
            if admin_choice == '8':
                break

            elif admin_choice == '1':
                try:
                    cur.execute("INSERT INTO cs VALUES (%s, %s, %s)", (
                        int(input("Enter SNo: ")),
                        input("Product Name: "),
                        int(input("Price: "))
                    ))
                    con.commit()
                    print("Product added successfully!")
                except Exception as e:
                    print(f"Error: {e}")

            elif admin_choice == '2':
                display_table('cs')

            elif admin_choice == '3':
                display_table('cs')
                try:
                    target = int(input("Enter product SNo: "))
                    new_price = int(input("New price: "))
                    cur.execute("UPDATE cs SET cost = %s WHERE sno = %s", 
                               (new_price, target))
                    con.commit()
                    print("Price updated successfully!")
                except Exception as e:
                    print(f"Error: {e}")

            elif admin_choice == '4':
                try:
                    cur.execute("INSERT INTO vip VALUES (%s, %s)", (
                        int(input("Enter SNo: ")),
                        input("Variety Name: ")
                    ))
                    con.commit()
                    print("Variety added successfully!")
                except Exception as e:
                    print(f"Error: {e}")

            elif admin_choice == '5':
                try:
                    cur.execute("INSERT INTO worker VALUES (%s, %s, %s)", (
                        int(input("Enter SNo: ")),
                        input("Worker Name: "),
                        int(input("Salary: "))
                    ))
                    con.commit()
                    print("Staff member added successfully!")
                except Exception as e:
                    print(f"Error: {e}")

            elif admin_choice == '6':
                display_table('worker')

            elif admin_choice == '7':
                display_table('worker')
                try:
                    target = int(input("Enter worker SNo: "))
                    new_salary = int(input("New salary: "))
                    cur.execute("UPDATE worker SET salary = %s WHERE sno = %s",
                               (new_salary, target))
                    con.commit()
                    print("Salary updated successfully!")
                except Exception as e:
                    print(f"Error: {e}")

            else:
                print("Invalid choice!")

    elif choice == '2':
        name = input("Your Name: ")
        phone = input("Contact Number: ")
        
        while True:
            print("\nCustomer Menu:")
            print("1. View Menu")
            print("2. Place Order")
            print("3. Return to Main Menu")
            customer_choice = input("Enter choice: ")
            
            if customer_choice == '3':
                break

            elif customer_choice == '1':
                display_table('cs')
                print("\nCake Varieties:")
                display_table('vip')

            elif customer_choice == '2':
                display_table('cs')
                try:
                    product_sno = int(input("Enter product SNo: "))
                    cur.execute("SELECT products FROM cs WHERE sno = %s", (product_sno,))
                    product = cur.fetchone()
                    
                    if not product:
                        print("Invalid selection!")
                        continue
                        
                    product = product[0]
                    quantity = int(input("Quantity: "))
                    
                    if product == 'Cake':
                        display_table('vip')
                        variety_sno = int(input("Enter variety SNo: "))
                        cur.execute("SELECT varieties FROM vip WHERE sno = %s", (variety_sno,))
                        variety = cur.fetchone()[0]
                        handle_transaction(name, phone, product, quantity, variety)
                    else:
                        handle_transaction(name, phone, product, quantity)
                        
                except ValueError:
                    print("Invalid input!")

            else:
                print("Invalid choice!")

    else:
        print("Invalid choice!")

# Clean up
cur.close()
con.close()