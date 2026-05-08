from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World! My FastAPI app is running on EC2 via Docker!"}

@app.get("/status")
def get_status():
    return {"status": "up and running"}
