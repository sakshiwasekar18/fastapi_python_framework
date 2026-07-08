from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
  return {
    "message":
    "hello"
  }


#about route 
@app.get("/about")
def about():
  
    return{
      "message":"this is about page"
    }
  
  
@app.get("/users")
def users():
   return{
      "users":["mohit","rohit","amit"]
   }
