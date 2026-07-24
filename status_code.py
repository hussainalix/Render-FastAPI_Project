from fastapi import FastAPI, status, HTTPException

app = FastAPI()

@app.post("/create_user", status_code= status.HTTP_201_CREATED)

def create_user():
    return {
        "message": "User created successfully."
    }

# Custom Response

@app.get("/user")

def get_users():

    return {
        "status": "Success",
        "message": "User Fetched",
        "data":{
            "name": "Hussain",
            "age": 20
        }
    }

# Error Handling

@app.get("/users/{user_id}")

def get_user(user_id: int):

    if user_id != 1:
        raise HTTPException(
            status_code= 404,
            detail= "User not found."
        )

    return {"message": "User found",
        "id": 1,
        "name": "Hussain"
    }
