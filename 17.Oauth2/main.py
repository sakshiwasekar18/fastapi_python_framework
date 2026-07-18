# OAuth2 is primarily an authorization framework, though it's commonly used alongside authentication
# It extracts the Bearer token from the Authorization header. It does not generate or verify the token
#hasing and token based acess
# User logs in using username/password.
# Server returns an Access Token.(jwt)
# Client sends
# Authorization:
# Bearer <token> Whoever bears (possesses) this token can access the resource.

# on every protected request.

from fastapi import FastAPI ,HTTPException ,Header ,Depends
from jose import jwt , JWTError
from datetime import datetime, timedelta, timezone
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer
from passlib.context import CryptContext

app = FastAPI()

SECRET_KEY = "mykey"
ALGORITHM = "HS256"
acess_token_exp_min = 30

#password hshing setup 
pwd_context = CryptContext(schemes=["bcrypt"],deprecated ="auto")

#Oauthsetup
oauth2_schema =OAuth2PasswordBearer(tokenUrl="login")

#dumy user DB
fake_user_db ={
  "admin":{
    "username":"admin",
    "hashed_password":pwd_context.hash("1234")
  }
}



# hash password
def hash_password(password:str):
  return pwd_context.hash(password)



# varify password
def varify_password(plain_password , hashed_password):
  return pwd_context.verify(plain_password , hashed_password)




def create_token (data:dict):
  to_encode = data.copy()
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


#login Api (OAuth2 form )
@app.post("/login")
def login(form_data :OAuth2PasswordRequestForm =Depends()):
  user = fake_user_db.get(form_data.username)
  
  if not user or not varify_password(form_data.password, user["hashed_password"]):
   
    raise HTTPException(
      status_code=404,
      detail=" invalid input"
    )
  access_token = create_token({"sub":form_data.username})
  return{
    
    "access_token": access_token,
      "token_type":"bearer"
          }


#token verification
def varify_token(token:str= Depends(oauth2_schema)): #You're manually reading a header named:
  try:
    payload = jwt.decode(token ,SECRET_KEY, algorithms=[ALGORITHM])
    username :str = payload.get("sub")
    if username is None:
      raise HTTPException(
        status_code=401,
        detail="invalid token"
      )
    return username
  
  except JWTError:
    raise HTTPException(
      status_code=401,
      detail="invalid or expired token"
    )
  

  
#protected route
@app.get("/protected")
def protected_route (username:str = Depends(varify_token)):
  return{
    "message":f"hello, {username}, you have access to this protected route !",
    "user": username
    }





