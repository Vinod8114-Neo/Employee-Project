from fastapi import FastAPI
from routes import router

app = FastAPI(
    title="Employee Management API",
    description="Employee CRUD application using FastAPI and AWS DynamoDB",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Employee Management API Project",
        "status": "Application running successfully"
    }


app.include_router(router)
