from fastapi import FastAPI, Depends, Header, HTTPException

app = FastAPI()

def common_logic():
    return{
        "message": "Common logic executed."
    }

@app.get("/home")

def home(data= Depends(common_logic)):
    return data


def verify_token(token: str= Header(None)):

    if token != "mysecrettoken":
        raise HTTPException(
            status_code= 401,
            detail= "Unauthorized"
        )
    
    return {
        "user": "Authorized"
    }

@app.get("/secure-data")

def secure_data(user= Depends(verify_token)):

    return {
        "message": "Secure data accessed",
        "user": user
    }