from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"hello": "world", "app": "gymbruh"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("gymbruh.main:app", host="0.0.0.0", port=8000, reload=True)
