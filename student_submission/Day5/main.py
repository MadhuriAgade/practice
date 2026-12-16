
from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector
import bcrypt

app = FastAPI()

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=" ",
    database="college_db"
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

    # Hash the password
    hashed_password = bcrypt.hashpw(
        data.password.encode('utf-8'),
        bcrypt.gensalt()
    )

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
        hashed_password.decode('utf-8')
    )

    cursor.execute(query, values)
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
    SELECT password FROM students
    WHERE email = %s
    """

    values = (data.email,)

    cursor.execute(query, values)
    result = cursor.fetchone()

    cursor.close()

    if result:
        stored_password = result[0].encode('utf-8')

        if bcrypt.checkpw(
            data.password.encode('utf-8'),
            stored_password
        ):
            return {"message": "Login successful"}

        else:
            return {"message": "Invalid email or password"}

    else:
        return {"message": "Invalid email or password"}
