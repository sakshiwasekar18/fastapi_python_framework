from fastapi import FastAPI
app=FastAPI()
@app.get("/user/{user_id}")

  
#dynamic routes /simple
def info(user_id:int):
  return{
    "message":f"your user id is {user_id}"
  }


#dynamic route as per datatype(str,int)

@app.get("/info/{id}")
def info(user_id:int):
   return{
      "user_id":user_id
   }