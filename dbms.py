import mysql.connector
from mysql.connector import Error
def create_connection(host, user, password, database=None):
    """
    create and return a connection object to the MySQL.
    """

    try:
        conn=mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            auth_plugin="mysql_native_password",
            use_pure=True,
            connection_timeout=10
        )
   #check if the connection is successful
        if conn.is_connected():
            print("connected to mysql")
            return conn
   #Handle connection errors
    except Error as e:
        print("connection error:",e)
    return None

def create_database(conn):
     """
     create the schooldb database if it does not already exit.
     """
     cursor = conn.cursor()
     cursor.execute("CREATE DATABASE IF NOT EXISTS SchoolDB")
     print("Database ready")
def create_table(conn):
     """
     create students and classes tables with a foreign key.
     """
     cursor=conn.cursor()
     #create student table
     cursor.execute("""
         CREATE TABLE IF NOT EXISTS students(
             student_id INT AUTO_INCREMENT PRIMARY KEY,
             student_name VARCHAR(255) ,
             age INT,
             class_id INT,
             grade VARCHAR(10),
         )
     """)
     #create classes table with foreign key
     cursor.execute("""
            CREATE TABLE IF NOT EXISTS classes(
                class_id INT AUTO_INCREMENT PRIMARY KEY,
                student_id INT,
                subject VARCHAR(255),
                score INT,
                FOREIGN KEY (student_id) REFERENCES students(student_id)
             )
                """)
     print("tables ready") 
def reset_tables(conn):
    """
    Deletes all records and resets AUTO_INCERMENT values
      """
    cursor=conn.cursor()
    cursor.execute("SET FOREIGN_KEY_CHECKS=0")
    cursor.execute("TRUNCATE TABLE classes")
    cursor.execute("TRUNCATE TABLE students")
    cursor.execute("SET FOREIGN_KEY_CHECKS=1")
    conn.commit()
    print(" /Tables cleaned &auto increment reset")
#------------
def insert_data(conn):
    """
    Insert sample data into students and classes tables.
    """
    cursor=conn.cursor()
    #Insert sample data into students table
    students=[
        ("lakshmi",14,"9th"),
        ("priya",15,"7th"),
        ("kavya",16,"9th"),
        ("bhagya",16,"10th"),
    ]
    
    cursor.executemany("INSERT INTO students (name, age,  grade) VALUES (%s,%s,%s)", students)
#fetch generated student ids from database
    cursor.execute("SELECT id FROM students")
    student_ids={name:sid for sid,name in cursor.fetchall()}
    classes=[
        (student_ids["lakshmi"],"math",85),
        (student_ids["lakshmi"],"science",90),
        (student_ids["priya"],"math",78),
        (student_ids["priya"],"science",88),
        (student_ids["kavya"],"math",92),
        (student_ids["kavya"],"science",95),
        (student_ids["bhagya"],"math",80),
        (student_ids["bhagya"],"science",85),
    ]
    #insert class records
    cursor.executemany("INSERT INTO Classes (student_id,subject,score) VALUES(%s,%s,%s)",
                       classes)
    conn.commit()
    print("sample data inserted safely")
    #display data
def display_data(conn):
    """
    display student records and join query results.
    """
    cursor=conn.cursor()
    print("\n Students:")
    #fetch student records
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(row)
    print("\n---- student scores (JOIN)----")
    cursor.execute("""
    SELECT s.name, c.subject, c.score
    FROM students s   
    JOIN classes c ON s.id = c.student_id
    """)
    for row in cursor.fetchall():
        print(row)
def update_and_delete(conn):
    cursor=conn.cursor()        
    cursor.execute(
        "UPDATE students SET grade=%s WHERE name=%s",
        ("10th","priya")
    )
    #delete a student record
    cursor.execute("""
          DELETE FROM Classes
          WHERE student_id IN (
             SELECT id FROM students WHERE name=%s,
        )
                   """,("kavya"))
    cursor.execute("DELETE FROM students WHERE name=%s",("kavya",))
    conn.commit()
    print(" updated and deleted safely")
    #MAIN PROGRAM EXECUTION
if __name__=="__main__":
    print("\n=====PYTHON DBMS PROGRAM STARTED=====\n")
    server=create_connection("localhost","root","priyalakshmi9")
    create_database(server)
    server.close()
    db=create_connection("localhost","root","priyalakshmi9","schooldb")
    create_table(db)    
    reset_tables(db)
    insert_data(db)
    display_data(db)
    db.close()
    #program end message
    print("\n=====PROGRAM COMPLETED SUCCESSFULLY ====")