from fastapi import FastAPI , status , HTTPException
from pydantic  import BaseModel

app=FastAPI()

@app.post("/create_user",status_code =status.HTTP_201_CREATED)
def create_user():
  return{
    "message":"user created"
  }

# A status code is a 3-digit number that the server sends back to tell the client what happened to its request.

#this is a custome response
@app.get("/user")
def get_user():
  return {
    "status":"success",
    "message":"user fetched",
    "data":{
      "name":"sakshi",
      "age":23
      }
  }

@app.get("/users/{user_id}")
def get_user(user_id:int):
  if user_id !=1:
    raise HTTPException(
      status_code=404,
      detail="user not found"
    )
  return{
    "id":1,
    "name":"Mohit"
  }