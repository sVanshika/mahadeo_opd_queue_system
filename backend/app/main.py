from fastapi import FastAPI
from .routers import patients

app = FastAPI()

app.include_router(patients.router)

@app.get("/")
def read_root():
    return {"message": "OPD Queue System API Running"}
