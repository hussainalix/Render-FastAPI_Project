from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/posts")

def get_posts():

    url = "https://jsonplaceholder.typicode.com/posts"

    response = requests.get(url)
    return response.json

# Get single post

@app.get("/posts/{post_id}")

def get_post(post_id: int):

    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    response = requests.get(url)
    return response.json()