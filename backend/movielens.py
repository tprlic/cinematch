from collections import defaultdict
from pathlib import Path
import re


DEFAULT_DATA_DIR = Path("data") / "ml-1m"


def load_movielens(data_dir=DEFAULT_DATA_DIR):
    data_dir = Path(data_dir)

    movies_file = data_dir / "movies.dat"
    ratings_file = data_dir / "ratings.dat"

    if not movies_file.exists():
        raise FileNotFoundError(
            f"Nije pronađena datoteka: {movies_file}"
        )

    if not ratings_file.exists():
        raise FileNotFoundError(
            f"Nije pronađena datoteka: {ratings_file}"
        )

    totals = defaultdict(float)
    counts = defaultdict(int)

    with ratings_file.open(encoding="latin-1") as file:
        for line in file:
            user_id, movie_id, rating, timestamp = (
                line.rstrip("\r\n").split("::")
            )

            movie_id = int(movie_id)
            totals[movie_id] += float(rating)
            counts[movie_id] += 1

    movies = []

    with movies_file.open(encoding="latin-1") as file:
        for line in file:
            movie_id, title, genres = (
                line.rstrip("\r\n").split("::")
            )

            movie_id = int(movie_id)
            count = counts[movie_id]

            average = totals[movie_id] / count if count else 0.0

            match = re.search(r"\((\d{4})\)$", title)
            year = int(match.group(1)) if match else None
            clean_title = re.sub(r"\s*\(\d{4}\)$", "", title)

            movies.append({
                "id": movie_id,
                "title": clean_title,
                "year": year,
                "genre": genres,
                "rating": round(average, 2),
                "ratings_count": count,
            })

    return movies
      