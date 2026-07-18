from fastapi import FastAPI
app = FastAPI()


#query parameters 
'''when u see /user?name=mohit
              /user?product =100
mostly used in filter, searching '''

@app.get ("/users")
def get_users(name :str=None): # this give null , str=null is the optional parameter
  return{
    "Name": name
  }

#handle error by optional parameters always give by default
#give default value 

@app.get("/product")
def product(limit :int=5):
  return{
    "limit":limit
  }

#http://127.0.0.1:8000/product?limit=300

#multiple query params
@app.get("/items")
def items(name:str=None,price:int =0):
  return{
    "name": name,
    "price":price
  }
#http://127.0.0.1:8000/items?name=icecream&price=50
 