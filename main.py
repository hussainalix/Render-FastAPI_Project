from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/users/{user_id}")

def get_user(name: str= None):

    return {"Name": name}



@app.get("/products")

def get_user(limit: int = 10):
    return {"Limit": limit}




@app.get("/items")

def get_user(name: str= None, price: int= 0):
    return {"name": name, "price": price}





# Nested model

class Address(BaseModel):

    city: str
    pincode: int

class User(BaseModel):

    name: str
    age: int
    adress: Address

@app.post("/create-user")

def create_user(user: User):
    return user




# Todos

todos = []

class Todo(BaseModel):

    id: int
    title: str
    completed: bool

@app.post("/todos")
def create_todo(todo: Todo):
    todos.append(todo)
    
    return {"message": "TODO added", "data": todo}


@app.get("/todos")
def get_todo():
    return todos


@app.get("/todos {todo_id}")

def get_todo(todo_id: int):
    
    for todo in todos:
        if todo.id == todo_id:
            return todo
    return {"error": "Todo not found."}


# Update Todos
@app.put("/todos {todo_id}")

def get_todo(todo_id: int, updated_todo: Todo):

    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = updated_todo
    
    return {"error": "Todo not found."}

# Delete Todos

@app.delete("/todos {todo_id}")

def delete_todo(todo_id: int):
    
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            return {"message": "Data deleted successfully."}
    
    return {"error": "Todo not found."}

users = []

class User(BaseModel):

    name: str
    age: int

@app.post("/users")

def create_user(user: User):

    users.append(user)
    return {"message": "User created successfully.", "data": user}

@app.put("/users{user_id}")

def updated_user(user_id: int, user: User, notify: bool= False):

    if user_id < len(users):
        users[user_id] = user
        return {"message": "User updated successfully.", "notify": notify, "data": user}
    
    return {"error": "User not found."}

