from fastapi import FastAPI, HTTPException, Depends, Header
from jose import jwt
from datetime import datetime, timedelta

app = FastAPI()

# Create token

SECRECT_KEY = "mysecret"

ALGORITHM = "HS256"

def create_token(data: dict):

    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes= 30)

    to_encode.update({
        "exp": expire
    })

    token = jwt.encode(to_encode, SECRECT_KEY, algorithm= ALGORITHM)
    return token

# Login API

@app.post("/login")

def login(username: str, password: str):

    if username != "admin" or password != "1234":

        raise HTTPException(status_code= 404, detail= "Invalid username and password.")
    
    token = create_token({
        "sub": username
    })

    return {
        "access token": token
    }

# Verify token

def verify_token(token: str= Header(None)):

    try:
        payload = jwt.decode(token, SECRECT_KEY, algorithms= [ALGORITHM])
        return payload

    except:
        raise HTTPException(status_code= 404, detail= "Invalid or expired token.")
    
    
@app.get("/secure")

def secure_data(user= Depends(verify_token)):

    return {
        "message": "Secure data accessed.",
        "user": user
    }