from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

app = FastAPI()

# Setting up limiter

limiter = Limiter(key_func= get_remote_address)
app.state.limiter = limiter

@app.exception_handler(RateLimitExceeded)

def rate_limit_handler(request: Request, exc: RateLimitExceeded):

    return JSONResponse(
        status_code= 429,
        content= {"detail": "Too many requests"}
    )

# Rate limiter API

@app.get("/data")
@limiter.limit("5/minute")

def get_data(request: Request):

    return {
        "message": "Success"
    }