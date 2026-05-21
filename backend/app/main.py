from fastapi import FastAPI

app = FastAPI(title="Delivery System API")

@app.get("/")
def root():
    return {"message": "API Online"}
