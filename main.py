import sqlite3

DATABASES = {
    "1": "db1.sqlite",
    "2": "db2.sqlite",
    "3": "db3.sqlite"
}

TABLES = ["Movies", "Directors", "Actors", "Reviews", "Studios"]

def connect_to_database():
    print("\nSelect a database:")
    for key, db in DATABASES.items():
        print(f"{key}. {db}")
    
    choice = input("Enter choice: ").strip()
    if choice not in DATABASES:
        print("Invalid choice.")
        return None
    
    db_path = DATABASES[choice]
    conn = sqlite3.connect(db_path)
    print(f"Connected to {db_path}")
    return conn

def print_table(conn):
    print("\nWhich table do you want to print?")
    for i, t in enumerate(TABLES, start=1):
        print(f"{i}. {t}")
    
    try:
        t_choice = int(input("Enter choice: ").strip()) - 1
        table = TABLES[t_choice]
    except:
        print("Invalid choice.")
        return
    
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM {table}")
    rows = cursor.fetchall()

    print(f"\n--- {table} ---")
    for row  in rows:
        print(row)
    print("----------------\n")

def update_row(conn):
    print("\nWhich table do you want to update?")
    for i, t in enumerate(TABLES, start=1):
        print(f"{i}. {t}")

    try:
        t_choice = int(input("Enter choice: ").strip()) - 1
        table = TABLES[t_choice]
    except:
        print("Invalid choice.")
        return
    
    id_val = input(f"Enter ID of row to update in {table}: ")
    column = input("Enter column name to update: ")
    value = input("Enter new value: ")

    cursor = conn.cursor()

    try:
        cursor.execute(f"UPDATE {table} SET {column} = ? WHERE ID = ?", (value, id_val))
        conn.commit()
        print("\nUpdate successful!\n")
    except Exception as e:
        print(f"Error updating: {e}")

def main():
    while True:
        print("\n--- Database Access Program ---")
        print("1. Connect to database")
        print("2. Exit")

        choice = input("Choice: ").strip()

        if choice == "1":
            conn = connect_to_database()
            if not conn:
                continue

            while True:
                print("\n--- Actions ---")
                print("1. Print table")
                print("2. Update row")
                print("3. Disconnect")

                action = input("Enter choice: ").strip()

                if action == "1":
                    print_table(conn)
                elif action == "2":
                    update_row(conn)
                elif action == "3":
                    conn.close()
                    print("Disconnected.\n")
                    break
                else:
                    print("Invalid option.")
        
        elif choice == "2":
            print("Goodbye! :)")
            break

        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()