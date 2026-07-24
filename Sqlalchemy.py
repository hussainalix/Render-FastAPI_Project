from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from sqlalchemy import Column, Integer, String
from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()

DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(DATABASE_URL, connect_args= {"check_same_thread": False})

sessionlocal = sessionmaker(bind= engine)

base = declarative_base()

class Todo(base):

    __tablename__ = "todo"  


    id = Column(Integer, primary_key= True, index= True)
    title = Column(String)
    completed = Column(String)

base.metadata.create_all(bind= engine)

def get_db():
    db = sessionlocal()
    try:

        yield db
    finally:
        db.close()

@app.get("/")

def home(db: Session= Depends(get_db)):
    return {
        "message": "DB Connected Successfully."
    }


# Post Function
@app.post("/todos")

def create_todo(title: str, db: Session= Depends(get_db)):

    todo = Todo(title= title, completed= "False")
    db.add(todo)
    db.commit()
    db.refresh(todo)

    return {
        "message": "Todo created",
        "data": todo
    }

# Read all data

@app.get("/todos")

def get_todos(db: Session= Depends(get_db)):

    todos = db.query(Todo).all()

    return {
        "total data": len(todos),
        "original data": todos
    }

# Reading data based on id

@app.get("/todos/{todo_id}")

def get_todo(todo_id= int, db: Session= Depends(get_db)):

    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code= 404, detail= "Error! Todo not found.")
    
    return {
        "message": "Success! Todo found.",
        "data": todo
    }

# Update todo based on id

@app.put("/todos/{todo_id}")

def update_todo(todo_id: int, title: str, db: Session= Depends(get_db)):

    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code= 404, detail= "Error! Todo not found.")
    
    todo.title = title
    db.commit()
    
    return {
        "message": "Success! Todo updated.",
        "data": todo
    }


# Delete todos

@app.delete("/todos/{todo_id}")

def delete_todo(todo_id: int, db: Session= Depends(get_db)):

    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:

         raise HTTPException(status_code= 404, detail= "Error! Todo not found.")
    
    db.delete(todo)
    db.commit()
    
    return {
        "message": "Success! Todo deleted.",
        "data": todo
    }
