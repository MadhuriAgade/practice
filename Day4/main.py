from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app = FastAPI()

connection = mysql.connector.connect (
    host = "localhost",
    user = "root",
    password = "MyNewPass123!",
    database = "college_db"
)

class Student(BaseModel):
    name: str
    email: str
    course: str
    Batch: str
    address: str
    password: str

@app.post("/register")
def register(data: Student):
    cursor = connection.cursor()
    query = """
    INSERT INTO students (name,email,course,Batch,address,password)
    VALUES (%s,%s,%s,%s,%s,%s)      
    """
    values = (
        data.name,
        data.email,
        data.course,
        data.Batch,
        data.address,
        data.password
    )
    cursor.execute(query,values)
    connection.commit()
    cursor.close()

    return {"message": "Student registered successfully"}

class Login(BaseModel):
    email: str
    password: str   

@app.post("/login")
def login(data: Login):
    cursor = connection.cursor()

    query = """
    SELECT * FROM students
    WHERE email = %s AND password = %s
    """

    values = (data.email, data.password)

    cursor.execute(query, values)
    result = cursor.fetchone()

    cursor.close()

    if result:
        return {"message": "Login successful"}
    else:
        return {"message": "Invalid email or password"}     