from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def greet():
    return{
        "result":"Everything is fine"
    }

@app.post("/add")
def add (a:int,b:int):
    return{
        "addition":a+b
    }