from fastapi import FastAPI, Depends,Header,HTTPException

app=FastAPI()

# def comman_logic():
#   return{
#     "message":"comman logic executed"


#   }
# @app.get("/home")
# def home(data=Depends(comman_logic)):
#   return data

#resusable logic : same function used in multiple api 
# def get_current_user():
#   return{
#     "name":"mohini",
#     "age":90
#   }
# @app.get("/profile")
# def info(user=Depends(get_current_user)):
#   return user

# @app.get("/dashboard")
# def info(user=Depends(get_current_user)):
#   return user


#
def verify_token(token:str=Header(None)):
  if token !="tokenhidden":
    raise HTTPException(
      status_code=401,
      detail= "unauthorised user"
    )
  return{
    "message":"authorised user"
  }

@app.get("/secure data")
def secure_data(user=Depends(verify_token)):
  return{
    "message":"secure data accessed",
    "user": user
  }

