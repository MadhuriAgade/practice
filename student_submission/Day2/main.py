from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector

app = FastAPI()

class Input(BaseModel):
    name : str
    email : EmailStr
    address : str
    Batch :str

@app.get("/health")
def health():
    return {
        "message":"Everything is fine"
    }

@app.post("/insert")
def insert(data:Input):
    return {
        "result": data.name + " " + data.email +" " + data.address+" "+" "+ data.Batch
    }

    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "MyNewPass123!",
        database = "college_db"
    )
    print("Database connected successfully")

    cursor = connection.cursor()
    query = """
    insert into students (name,email,course,Batch)
    values(%s,%s,%s,%s)
    """
    values = (data.name, data.email, data.course, data.Batch)
    cursor.execute(query,values)
    connection.commit()
    print("Student inserted succesfully")

    print(cursor.fetchone())
    connection.commit()
    print("Student record updated")

    return {
                "message": "Student inserted successfully",
                "name": data.name,
                "email": data.email,
                "course": data.course,
                "Batch": data.Batch
            }