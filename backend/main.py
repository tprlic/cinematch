from fastapi import FastAPI, HTTPException

from backend.movies import movies

app = FastAPI(
    title="CineMatch API",
    description="API za distribuirani sustav preporuke filmova",
    version="0.2.0",
)


@app.get("/")
def home():
    return {
        "message": "Dobrodošli u CineMatch API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/movies")
def get_movies():
    return movies


@app.get("/movies/{movie_id}")
def get_movie(movie_id: int):
    for movie in movies:
        if movie["id"] == movie_id:
            return movie

    raise HTTPException(
        status_code=404,
        detail="Film nije pronađen",
    )
