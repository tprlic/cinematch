from fastapi import FastAPI, HTTPException, Query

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



@app.get("/recommendations")
def get_recommendations(
    genre: str | None = None,
    min_rating: float = Query(default=0, ge=0, le=10),
):
    results = movies

    if genre:
        results = [
            movie
            for movie in results
            if movie["genre"].lower() == genre.lower()
        ]

    results = [
        movie
        for movie in results
        if movie["rating"] >= min_rating
    ]

    return {
        "count": len(results),
        "recommendations": results,
    }

