from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = " ",
    database = "college_db"
)

app = FastAPI()

@app.get("/healthh")
def healthh():
    return {
        "message":"Everything is fine"
    }

class Input(BaseModel):
    name : str
    address : str
   
@app.post("/insert")
def insert(data:Input):
    return{
        "result": data.name + " " + data.address
    }

@app.get("/students")
def get_students():
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    cursor.close()
    return students

@app.put("/update/{student_id}")
def update_students(student_id: int,data: Input):
    cursor = connection.cursor()
    query = "UPDATE students SET name=%s, address=%s WHERE id=%s"
    values = (data.name,data.address,student_id)
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    return{
        "message" : "Student updated successfully"
    }

@app.delete("/delete/{student_id}")
def delete_student(student_id: int):
    cursor = connection.cursor()
    query = "DELETE FROM students WHERE id = %s"
    values = (student_id,)
    cursor.execute(query,values)
    connection.commit()
    cursor.close()
    return {
        "message": "Student deleted Successfully"
        }