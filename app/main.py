from fastapi import FastAPI
from .database import engine
from .models import Base
from .routes import users, tasks

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(users.router)
app.include_router(tasks.router)


@app.get("/")
def root():
    return {"message": "Secure Task API running"}
