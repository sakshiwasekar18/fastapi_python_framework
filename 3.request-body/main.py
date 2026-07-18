from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Users(BaseModel):
  name:str
  age:int


@app.post("/create-user")
def  create_user(user:Users):
  return{
    "message":"user created",
    "data":user
  }

# @app.post("/create-user")
# def create_user(name:str,age:int):
#   return{
#   "name":name,
#   "age":age
# }
