from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
app = FastAPI()

class Input(BaseModel):
    name : str
    email:EmailStr
    address:str

@app.post("/insert")
def insert(data:Input):
    return{
        "fields are":data.name+" "+data.address
    }    