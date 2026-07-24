from fastapi import FastAPI

app = FastAPI(title= "FastAPI")

@app.get("/")

def home():
    return {"status": "Success", "message": "Your Backend Server has been loaded successfully."}

@app.get("/project-info")

def get_info():
    return {"developer_role": "Data Annotator & ML Learner",
            "current_focus": "FastAPI Backend Integration"}