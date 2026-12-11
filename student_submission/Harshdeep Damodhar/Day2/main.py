
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to my first API"
        " This is second file"
    }

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    cource: str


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
        "message": "Student inserted successfully",
    }
