from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()
todos=[]

class Todo(BaseModel):
  id:int
  title:str
  completed:bool

#post a data
@app.post("/todos")
def create_todo(todo:Todo):
  todos.append(todo)
  return{
    "message":"TODO added",
    "data": todo
  }

#get all data
@app.get("/todos")
def get_todo():
  return todos

 #get by id
@app.get("/todos/{todo_id}")
def get_todo_id(todo_id:int):
  for todo in todos :
    if todo.id == todo_id:
      return todo
    else:
      return{
        "message":"todo not found"
      }

#update a data

@app.put("/todos/{todo_id}")
def update_todo (todo_id:int, updated_todos:Todo):
  for index , todo in enumerate(todos): #enumerate() takes a collection and returns both the index and the value for each item.
    if todo.id == todo_id:
      todos[index] = updated_todos
      return {
        "message":"data updated",
        "data":updated_todos
      }
  return {"error":"todo not found"}

#delete a todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int):
  for index ,todo in enumerate(todos):
    if todo.id == todo_id:
      todos.pop(index)
      return{
        "message" : f"data deletedd for {todo}"   #todo is not an integer or a string. It is a Pydantic model object.
                                                    # f"{todo}" it automatically converts the object to a string. The string representation of a Pydantic model looks like this:
      }
  return {"error": "todo not found"}


  
