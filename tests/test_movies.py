from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_get_movies():
    response = client.get("/movies")

    assert response.status_code == 200
    assert len(response.json()) == 5


def test_get_movie_by_id():
    response = client.get("/movies/1")

    assert response.status_code == 200
    assert response.json()["title"] == "The Shawshank Redemption"


def test_recommendations_by_genre():
    response = client.get("/recommendations?genre=Sci-Fi")

    assert response.status_code == 200
    data = response.json()

    assert data["count"] == 3
    assert all(
        movie["genre"] == "Sci-Fi"
        for movie in data["recommendations"]
    )


def test_recommendations_by_rating():
    response = client.get("/recommendations?min_rating=9.0")

    assert response.status_code == 200
    data = response.json()

    assert data["count"] == 2
    assert all(
        movie["rating"] >= 9.0
        for movie in data["recommendations"]
    )


def test_recommendations_by_genre_and_rating():
    response = client.get(
        "/recommendations?genre=Sci-Fi&min_rating=8.8"
    )

    assert response.status_code == 200
    data = response.json()

    assert data["count"] == 1
