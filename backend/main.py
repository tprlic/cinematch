from fastapi import FastAPI

app = FastAPI(
    title="CineMatch API",
    description="API za distribuirani sustav preporuke filmova",
    version="0.1.0",
)


@app.get("/")
def home():
    return {
        "message": "Dobrodošli u CineMatch API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }
