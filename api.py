from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Backend is running!"}

@app.get("/status")
def status():
    return {"bot": "online"}
