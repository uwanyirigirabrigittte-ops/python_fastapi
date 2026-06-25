from fastapi import FastAPI
from pydantic import BaseModel
from database import create_table, add_students, get_students, update_student, delete_student
from database import create_tableTeachers, add_teachers, get_teachers, update_teacher, delete_teacher
from database import create_tablecourses, add_courses, get_courses, update_course, delete_course

app = FastAPI()


create_table()
create_tableTeachers()
create_tablecourses()

@app.get("/")
def home():
    return {"message": "welcome to my API server"}



class Student(BaseModel):
    name: str
    age: int
    email: str
    country: str
    idnumber: int  

@app.post("/students")
def register_student(student: Student):
    
    add_students(student.name, student.age, student.email, student.country, student.idnumber)
    return {"message": "student registered", "student": student}

@app.get("/students/{id}")  
def student_detail(id: int):
   
    student = get_students(id)
    return student

@app.put("/students/{id}")
def student_update(id: int, student: Student):
    update_student(id, student.name, student.age, student.email, student.country, student.idnumber)
    return {"message": f"student with id {id} has been updated"}    

@app.delete("/students/{id}")
def student_delete(id: int):
    delete_student(id)
    return {"message": f"student with id {id} deleted"}
    


class Teacher(BaseModel):
    name: str
    age: int
    email: str
    country: str
    occupation: str
    idnumber: int

@app.post("/teachers")
def register_teacher(teacher: Teacher):
    add_teachers(teacher.name, teacher.age, teacher.email, teacher.country, teacher.occupation, teacher.idnumber)
    return {"message": "teacher registered", "teacher": teacher}

@app.get("/teachers")
def teachers_detail():
    all_teachers = get_teachers()
    
    return {"teachers": [dict(row) for row in all_teachers]}
 
@app.put("/teachers/{id}")
def teachers_update(id: int, teacher: Teacher):
    update_teacher(id, teacher.name, teacher.age, teacher.email, teacher.country, teacher.occupation, teacher.idnumber)
    return {"message": f"teacher with id {id} has been updated"}    

@app.delete("/teachers/{id}")
def teachers_delete(id: int):
    delete_teacher(id)
    return {"message": f"teacher with id {id} deleted"} 
    


class Course(BaseModel):
    course_code: str
    title: str
    credit: int
    department: str
      
@app.post("/courses")
def register_course(course: Course):
    
    add_courses(course.course_code, course.title, course.credit, course.department)
    return {"message": "course registered", "course": course}

@app.get("/courses")
def course_detail_route():  
    all_courses = get_courses()  
    return {"courses": [dict(row) for row in all_courses]}

@app.put("/courses/{id}")
def courses_update(id: int, course: Course):
    update_course(id, course.course_code, course.title, course.credit, course.department)
    return {"message": f"course with id {id} has been updated"}    

@app.delete("/courses/{id}")
def courses_delete(id: int):
    delete_course(id)
    return {"message": f"courses with id {id} deleted"} 
