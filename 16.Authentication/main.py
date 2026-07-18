#install jwt librabry :  pip install python-jose  
# (javascript object  signing and encription)

from fastapi import FastAPI , HTTPException,Depends,Header
from jose import jwt 
from datetime import datetime , timedelta ,timezone

app=FastAPI()
#server has this 
SECRET_KEY ="mysecret"

# hashing algo Algorithm used to sign the token
ALGORITHM ="HS256"

def create_token (data:dict):
  to_encode =data.copy()
  expire = datetime.now(timezone.utc) + timedelta(minutes=10)
  to_encode.update({
    "exp":expire
  })
  token = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM) #This converts the payload into a JWT string
  return token

# payload{
#     "sub": "admin",
#     "exp": 2026-07-13 12:10
# }


#login Api ()
def login(username:str,password :str):
  if username != "admin" or password != "1234": 
    raise HTTPException(
      status_code=404,
      detail=" invalid input"
    )
  token =create_token(
    {
      "sub": username # sub is a standard JWT claim used to identify the authenticated user.
    }
  )
  return{
    "access_token": token
  }

#token verification
def varify_token(token:str= Header(None)): #You're manually reading a header named:
  try:
    payload = jwt.decode(token ,SECRET_KEY, algorithms=[ALGORITHM])
    return payload
  
  except:
    raise HTTPException(
      status_code=401,
      detail="invalid or expired token"
    )
  
#protected route
@app.get("/secure")
def secure_data(user=Depends(varify_token)):
  return{
    "message":"Secure data aacesssed",
    "user": user
    }



@app.post("/login")
def login(username: str, password: str):

    # Dummy authentication
    if username != "admin" or password != "1234":
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    token = create_token({
        "sub": username
    })

    return {
        "access_token": token,
        "token_type": "Bearer"
    }

