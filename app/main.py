from fastapi import FastAPI

app = FastAPI(title="Draco V1")


@app.get("/")
async def root():
    return {
        "message": "Draco V1 Backend Running"
    }