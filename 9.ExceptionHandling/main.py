from fastapi import FastAPI , HTTPException , Request
from fastapi.responses import JSONResponse


app = FastAPI()



# custom error
class UserNotFound(Exception):
  def __init__(self, name:str):
    self.name=name


# global exception handler 
# "Whenever UserNotFound is raised anywhere in this FastAPI application, use this function to handle it."


@app.exception_handler(UserNotFound)
def user_not_found(request:Request, exc:UserNotFound):
  return JSONResponse(
    status_code=404,
    content={
      "status":"error",
      "message":f"user {exc.name} not found"
    }
  )


@app.get("/user/{name}")
def get_user(name:str):
  if name != "sakshi":
    raise UserNotFound(name)
  return{
    "name": name
  }

  
#built in error

# @app.get("/users/{user_id}")
# def user(user_id:int):
#   if user_id !=1:
#     raise HTTPException(
#       status_code=404,
#       detail="user not found"
#     )
#   return{
#     "id": 1,
#     "name":"mohit"
#   }
