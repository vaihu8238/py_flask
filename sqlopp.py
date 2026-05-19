import pymysql

try:
    # 1. Connect to MySQL Server (Initially without database)
    conn = pymysql.connect(
        host='127.0.0.1',
        user='root',
        password='',
        port=3306
    )
    cursor = conn.cursor()

    # 2. Create and Select Database
    cursor.execute("CREATE DATABASE IF NOT EXISTS school_db")
    cursor.execute("USE school_db")
    print("--- Database 'school_db' Ready ---")

    # 3. Create Table
    table_query = """
    CREATE TABLE IF NOT EXISTS student (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        email VARCHAR(100),
        course VARCHAR(50)
    )
    """
    cursor.execute(table_query)
    print("Table 'student' is ready!")

    # 4. Insert Data (Example of executemany for efficiency)
    students_data = [
        ('Am', 'am@test.com', 'Java'),
        ('Ra', 'ra@test.com', 'C++'),
        ('Pri', 'pri@test.com', 'Data Science')
    ]
    
    # We use IGNORE or check logic so we don't duplicate data every time we run the script
    cursor.executemany("INSERT INTO student (name, email, course) VALUES (%s, %s, %s)", students_data)
    conn.commit()
    print(f"Success: {cursor.rowcount} records handled!")

    # 5. Fetch and Display Data (Formatted Table)
    cursor.execute("SELECT * FROM student")
    students = cursor.fetchall()

    print("\n" + "="*65)
    print(f"{'ID':<5} | {'Name':<15} | {'Email':<25} | {'Course':<15}")
    print("-" * 65)

    for row in students:
        print(f"{row[0]:<5} | {row[1]:<15} | {row[2]:<25} | {row[3]:<15}")
    
    print("="*65)

# __________________________data filter using name _______________________________________

    search_name = input("\nName Enter kijiye: ")

    # Easy Method: Direct variable ko string ke andar daal diya
    # Humne LIKE isliye use kiya hai taaki agar aap '1' likhein toh 1, 10, 11 sab dikh jaye
    search_query = f"SELECT * FROM student WHERE name LIKE '%{search_name}%'"

    cursor.execute(search_query) # Ab yahan sirf query pass karni hai, koi tuple nahi!

    results = cursor.fetchall()

    if results:
        print(f"\n--- Results for Name: {search_name} ---")
        print(f"{'ID':<5} | {'Name':<15} | {'Email':<25} | {'Course':<15}")
        print("-" * 65)
        for row in results:
            print(f"{row[0]:<5} | {row[1]:<15} | {row[2]:<25} | {row[3]:<15}")
    else:
        print(f"Sorry, '{search_name}' naam ka koi student nahi mila.")

# __________________________data filter using id_______________________________________

    search_id = input("\nID Enter kijiye: ")

    # Easy Method: Direct variable ko string ke andar daal diya
    # Humne LIKE isliye use kiya hai taaki agar aap '1' likhein toh 1, 10, 11 sab dikh jaye
    search_query = f"SELECT * FROM student WHERE id LIKE '%{search_id}%'"

    cursor.execute(search_query) # Ab yahan sirf query pass karni hai, koi tuple nahi!

    results = cursor.fetchall()

    if results:
        print(f"\n--- Results for ID: {search_id} ---")
        print(f"{'ID':<5} | {'Name':<15} | {'Email':<25} | {'Course':<15}")
        print("-" * 65)
        for row in results:
            print(f"{row[0]:<5} | {row[1]:<15} | {row[2]:<25} | {row[3]:<15}")
    else:
        print(f"Sorry, '{search_id}' matching ID nahi mili.")

except Exception as e:
    print(f"Error occurred: {e}")

finally:
    if 'conn' in locals() and conn.open:
        conn.close()
        print("\nConnection closed.")