
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to my first API",
        "info": "This is second file"
    }


class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str


connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="practicevac"
)

print("Database connected successfully")

cursor = connection.cursor()

@app.post("/student")
def create_student(data: StudentCreate):

    query = """
    INSERT INTO students (name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (data.name, data.email, data.course)

    cursor.execute(query, values)
    connection.commit()

    return {
        "message": "Student inserted successfully"
    }


@app.get("/students")
def get_students():
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * from students")
    students=cursor.fetchall()
    cursor.close()
    return students

@app.get("/students/{student_id}")
def get_student(student_id: int):
    cursor = connection.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (student_id,)
    )
    student = cursor.fetchone()
    cursor.close()
    if student is None:
        return {"error": "Student not found"}
    return student

@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentCreate):

    cursor = connection.cursor()

    query = """
    UPDATE students
    SET name = %s, email = %s, course = %s
    WHERE id = %s
    """

    values = (
        student.name,
        student.email,
        student.course,
        student_id
    )

    cursor.execute(query, values)
    connection.commit()

    updated_rows = cursor.rowcount
    cursor.close()

    if updated_rows == 0:
        return {"error": "Student not found"}

    return {"message": "Student updated successfully"}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = %s",
        (student_id,)
    )

    connection.commit()

    deleted_rows = cursor.rowcount
    cursor.close()

    if deleted_rows == 0:
        return {"error": "Student not found"}

    return {"message": "Student deleted successfully"}