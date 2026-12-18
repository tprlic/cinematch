from backend.movielens import load_movielens


def test_load_movielens(tmp_path):
    (tmp_path / "movies.dat").write_text(
        "1::Example Movie (2000)::Comedy|Drama\n"
        "2::Another Movie (2005)::Action\n",
        encoding="latin-1",
    )

    (tmp_path / "ratings.dat").write_text(
        "1::1::5::1000\n"
        "2::1::3::1001\n"
        "1::2::4::1002\n",
        encoding="latin-1",
    )

    movies = load_movielens(tmp_path)

    assert len(movies) == 2

    first = movies[0]
    assert first["title"] == "Example Movie"
    assert first["year"] == 2000
    assert first["genre"] == "Comedy|Drama"
    assert first["rating"] == 4.0
    assert first["ratings_count"] == 2

    second = movies[1]
    assert second["title"] == "Another Movie"
    assert second["rating"] == 4.0
    assert second["ratings_count"] == 1
      