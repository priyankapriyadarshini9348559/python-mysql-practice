from db_connection import get_connection
import mysql.connector

try:
    # 1️⃣ Connect to MySQL
    connection = get_connection()

    if connection.is_connected():
        print("✅ MySQL connected successfully")

    cursor = connection.cursor()

    # 2️⃣ Create table if not exists
    create_table_query = """
    CREATE TABLE IF NOT EXISTS student (
        id INT PRIMARY KEY,
        name VARCHAR(50)
    )
    """
    cursor.execute(create_table_query)
    print("✅ Table 'student' created successfully")

    # 3️⃣ Insert data (skip duplicates)
    insert_query = "INSERT INTO student(id,name) VALUES (%s,%s)"
    values = [
        (1, 'priyanka'),
        (2, 'priya'),
        (3, 'mamun')
    ]
    try:
        cursor.executemany(insert_query, values)
        connection.commit()
        print("✅ Data inserted successfully")
    except mysql.connector.errors.IntegrityError:
        print("⚠️ Data already exists, skipping insert")

    # 4️⃣ Update data
    update_query = "UPDATE student SET name=%s WHERE id=%s"
    update_values = ('sushil', 2)  # correct order: (name, id)
    cursor.execute(update_query, update_values)
    connection.commit()
    print("✅ Data updated successfully")

    # 5️⃣ Select / fetch data
    cursor.execute("SELECT * FROM student")
    rows = cursor.fetchall()
    print("✅ Data from student table:")
    for row in rows:
        print(row)

except Exception as e:
    print("❌ Error:", e)

finally:
    # 6️⃣ Close connection
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("✅ Connection closed")
