
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# class Users(BaseModel):
#     name: str
#     age: int
#     email: str

# @app.post("/create-user")
# def create_user(user: Users):
#     return {
#         "message": "user created",
#         "data": user
#     }


# Nested json 
class Address(BaseModel):
    city:str
    pincode:int

class User(BaseModel):
    name:str
    age:int
    address:Address

@app.post("/user_info")
def create_user(user:User):
    return user