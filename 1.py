import pymysql

try:
    # 1. Server se connect karein (Database mention mat kijiye abhi)
    conn = pymysql.connect(
        host='127.0.0.1',
        user='root',
        password='',
        port=3306,
        database='school_db'
    )
    cursor = conn.cursor()

#     # Pehle Database banaiye
#     cursor.execute("CREATE DATABASE IF NOT EXISTS school_db")
    
#     # Database ko SELECT karein (Sabse zaroori step)
#     cursor.execute("USE school_db")
#     print("--- Database 'school_db' Selected ---")

#     # Table banane ki Query
#     # VARCHAR(100) matlab text ki limit 100 characters hogi
#     table_query = """
#     CREATE TABLE IF NOT EXISTS student (
#         id INT AUTO_INCREMENT PRIMARY KEY,
#         name VARCHAR(100) NOT NULL,
#         email VARCHAR(100),
#         course VARCHAR(50)
#     )
#     """
#     cursor.execute(table_query)
#     print("Table 'student' created successfully!")

#     # Table ban gayi ya nahi, confirm karne ke liye
#     cursor.execute("SHOW TABLES")
#     print("\nTables in school_db:")
#     for table in cursor:
        # Jab hum upar SHOW TABLES command chalate hain, toh MySQL saari tables ki ek list bhejta hai.
        # cursor ek container ki tarah kaam karta hai jisme wo list aa jati hai.
# for loop us list mein se ek-ek karke table ka naam uthata hai.
        # print(f"-> {table[0]}")

# print(f"-> {table[0]}")
# table ek tuple (list jaisa) hota hai.

# table[0] ka matlab hai us list ki pehli cheez (yani table ka naam) ko print karna.

# Isse aapko terminal mein dikhta hai: -> student.



# Insert Query
    # %s ka matlab hai placeholders (taki data safely insert ho sake)
    # sql_query = "INSERT INTO student (name, email, course) VALUES (%s, %s, %s)"
    
    # # Jo data aapko insert karna hai (Values)
    # values = ("Vaibhavi", "vaibhavi@email.com", "Python Development")

    #  Query execute karein
    # cursor.execute(sql_query, values)

    #  COMMIT - Sabse zaroori step!
    # conn.commit()


# executemany() ka use tab hota hai jab aapko ek se zyada records insert karne hote hain. Aap ek list of tuples bana sakte hain jisme har tuple ek record represent karta hai, aur phir executemany() se saare records ek saath insert kar sakte hain.

#     students_data = [
#     ('Am', 'am@test.com', 'Java'),
#     ('Ra', 'ra@test.com', 'C++'),
#     ('Pri', 'pri@test.com', 'Data Science')
# ]

#     cursor.executemany("INSERT INTO student (name, email, course) VALUES (%s, %s, %s)", students_data)
#     conn.commit()
    
#     print(f"Success: {cursor.rowcount} record inserted!")
    

# print("--- Student Registration System ---")

#  User se data maango
#     print("--- Enter Student Details ---")
#     n = str(input("Enter Name: "))
#     e = input("Enter Email: ")
#     c = input("Enter Course: ")

# #  Data ko table mein insert karo
#     sql = "INSERT INTO student (name, email, course) VALUES (%s, %s, %s)"
#     val = (n, e, c)

#     cursor.execute(sql, val)
#     conn.commit()
#     print("Student details inserted successfully!")


# '''show data'''
#     cursor.execute("SELECT * FROM student")
#     students = cursor.fetchall()  # fetchall() se saare records milte hain

#     print("\n--- Registered Students ---")
#     for row in students:
#         print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]}")


# # # Data ko fetch (get) karna
#     # 1. SQL Query: Saara data mangwao
    # cursor.execute("SELECT * FROM student")
#     students = cursor.fetchall()  # fetchall() se saare records milte hain

#     # 3. Design: Header print karo
#     print("\n" + "="*60)
#     print(f"{'ID':<5} | {'Name':<15} | {'Email':<20} | {'Course':<15}")

#     # Yahan sabse zaroori cheez hai :<number>.Iska matlab hai Left Alignment.ID:<5 ka matlab hai: "ID" likho aur uske baad 5 spaces tak ki jagah pakki kar lo. wajah se saare columns ek ke niche ek perfect line mein aate hain, tede-mede nahi hote.
    
#     print("-" * 60)

#     # 4. Loop: Ek-ek karke saari lines print karo
#     for row in students:
#         print(f"{row[0]:<5} | {row[1]:<15} | {row[2]:<20} | {row[3]:<15}")
        
        

#     print(f"\nSuccess! All student data is displayed.")

    # rows = cursor.fetchone()

    # if rows:
    #     row1 = rows  # Assign the fetched row to 'row'
    #     print("--- Pehla Student ---")
    #     print(f"ID: {row1[0]}")
    #     print(f"Name: {row1[1]}")
    #     print(f"Email: {row1[2]}")
    #     print(f"Course: {row1[3]}")
    # else:
    #     print("Table khali hai!")
    # conn.commit()

    # conn.close()




# __________________________data filter using name _______________________________________

    # --- Search Filter Section ---

    # cursor.execute("SELECT * FROM student")

    # search_name = input("\nName Enter kijiye: ")

    # # Easy Method: Direct variable ko string ke andar daal diya
    # # Humne LIKE isliye use kiya hai taaki agar aap '1' likhein toh 1, 10, 11 sab dikh jaye
    # search_query = f"SELECT * FROM student WHERE name LIKE '%{search_name}%'"

    # cursor.execute(search_query) # Ab yahan sirf query pass karni hai, koi tuple nahi!

    # results = cursor.fetchall()

    # if results:
    #     print(f"\n--- Results for Name: {search_name} ---")
    #     print(f"{'ID':<5} | {'Name':<15} | {'Email':<25} | {'Course':<15}")
    #     print("-" * 65)
    #     for row in results:
    #         print(f"{row[0]:<5} | {row[1]:<15} | {row[2]:<25} | {row[3]:<15}")
    # else:
    #     print(f"Sorry, '{search_name}' naam ka koi student nahi mila.")
        
# ____________________________________data filter using id_________________________________________

    # cursor.execute("SELECT * FROM student")

    # search_id = input("\nID Enter kijiye: ")

    # # Easy Method: Direct variable ko string ke andar daal diya
    # # Humne LIKE isliye use kiya hai taaki agar aap '1' likhein toh 1, 10, 11 sab dikh jaye
    # search_query = f"SELECT * FROM student WHERE id LIKE '%{search_id}%'"

    # cursor.execute(search_query) # Ab yahan sirf query pass karni hai, koi tuple nahi!

    # results = cursor.fetchall()

    # if results:
    #     print(f"\n--- Results for ID: {search_id} ---")
    #     print(f"{'ID':<5} | {'Name':<15} | {'Email':<25} | {'Course':<15}")
    #     print("-" * 65)
    #     for row in results:
    #         print(f"{row[0]:<5} | {row[1]:<15} | {row[2]:<25} | {row[3]:<15}")
    # else:
    #     print(f"Sorry, '{search_id}' matching ID nahi mili.")

# ____________________________________data filter using upadte_________________________________________4
#     cursor.execute("SELECT * FROM student")

# #
#     # 1. User se info lo

#     student_id = int(input("Kis Student ki ID update karni hai? "))
#     new_course = str(input("Naya Course name kya hai? "))
#     new_name = str(input("Naya name kya hai? "))
#     new_email = str(input("Naya email kya hai? "))



#     # 2. Easy Query (Direct variable string ke andar)
#     # Yaad rakhiye: Text values (course) ko single quotes '' mein rakhna zaroori hai
#     update_query = f"UPDATE student SET course = '{new_course}', name = '{new_name}', email = '{new_email}' WHERE id = {student_id}"

#     try:
#         cursor.execute(update_query)
        
#         # 3. Sabse Zaroori Step: Commit!
#         # Jab bhi data change karte hain (Update/Insert/Delete), commit() zaroori hai
#         conn.commit()
        
#         if cursor.rowcount > 0:
#             print(f"✅ Success! ID {student_id} ka data ab '{new_course}', '{new_name}', '{new_email}' ho gaya hai.")
#         else:
#             print(f"❌ Error: ID {student_id} database mein nahi mili.")

#     except Exception as e:
#         print(f"Kuch gadbad hui: {e}")


# ______________________________________data delate________________________________-
# 1. User se ID puchiye jise delete karna hai
    cursor.execute("SELECT * FROM student")
    del_id = int(input("\nKaunsi ID ka data delete karna hai? "))

    # 2. DELETE query banaiye
    # 'WHERE id = ...' lagana bahut zaroori hai, varna poori table saaf ho jayegi!
    delete_query = f"DELETE FROM student WHERE id = {del_id}"

    try:
        # 3. Query chalao
        cursor.execute(delete_query)
        
        # 4. Sabse zaroori: Commit karein taaki database mein change save ho jaye
        conn.commit()

        # Check karein ki kuch delete hua ya nahi
        if cursor.rowcount > 0:
            print(f"✅ Success: ID {del_id} ka data hamesha ke liye delete ho gaya!")
        else:
            print(f"❌ Error: ID {del_id} database mein nahi mili.")

    except Exception as err:
        print(f"Kuch gadbad hui: {err}")

except Exception as e:
    print(f"Error: {e}")



