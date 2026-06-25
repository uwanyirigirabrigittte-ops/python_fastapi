import sqlite3
from contextlib import contextmanager

sqlite_file_name = "school.db"

@contextmanager
def get_connection():
    connection = sqlite3.connect(sqlite_file_name)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def create_table():
    with get_connection() as connection:
        connection.execute('''CREATE TABLE IF NOT EXISTS students(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    age INTEGER NOT NULL,
                    email TEXT NOT NULL,
                    country TEXT NOT NULL,
                    id_number INTEGER NOT NULL 
                    )''')            

def add_students(name, age, email, country, id_number):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO students (name, age, email, country, id_number) VALUES(?,?,?,?,?)',
            (name, age, email, country, id_number)
        )

def get_students(student_id): 
    with get_connection() as connection:
        return connection.execute('SELECT * FROM students WHERE id=?', (student_id,)).fetchone()   

def update_student(student_id, name, age, email, country, id_number):
    with get_connection() as connection:
        connection.execute(
            'UPDATE students SET name = ?, age = ?, email = ?, country = ?, id_number = ? WHERE id = ?', 
            (name, age, email, country, id_number, student_id)
        )           

def delete_student(student_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM students WHERE id = ?', (student_id,))           


def create_tableTeachers():
    with get_connection() as connection:
        connection.execute(''' CREATE TABLE IF NOT EXISTS teachers(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    age INTEGER NOT NULL,
                    email TEXT NOT NULL,
                    country TEXT NOT NULL,
                    occupation TEXT NOT NULL,
                    id_number INTEGER NOT NULL
        )''')

def add_teachers(name, age, email, country, occupation, id_number): 
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO teachers(name, age, email, country, occupation, id_number) VALUES(?,?,?,?,?,?)',
            (name, age, email, country, occupation, id_number)
        )      

def get_teachers():
    with get_connection() as connection:
        return connection.execute('SELECT * FROM teachers').fetchall()     

def update_teacher(teacher_id, name, age, email, country, occupation, id_number):
    with get_connection() as connection:
        connection.execute(
            'UPDATE teachers SET name = ?, age = ?, email = ?, country = ?, occupation = ?, id_number = ? WHERE id = ?',  
            (name, age, email, country, occupation, id_number, teacher_id)
        )            

def delete_teacher(teacher_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM teachers WHERE id=?', (teacher_id,))



def create_tablecourses():
    with get_connection() as connection:
        connection.execute(''' CREATE TABLE IF NOT EXISTS courses(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    course_code TEXT NOT NULL,
                    title TEXT NOT NULL,
                    credit INTEGER NOT NULL,
                    department TEXT NOT NULL
        )''')

def add_courses(course_code, title, credit, department):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO courses(course_code, title, credit, department) VALUES(?,?,?,?)',
            (course_code, title, credit, department)
        )      

def get_courses():
    with get_connection() as connection:
        return connection.execute('SELECT * FROM courses').fetchall()     
         
def update_course(course_id, course_code, title, credit, department):
    with get_connection() as connection:
        connection.execute(
            'UPDATE courses SET course_code = ?, title = ?, credit = ?, department = ? WHERE id=?',
            (course_code, title, credit, department, course_id)
        )               

def delete_course(course_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM courses WHERE id=?', (course_id,))
