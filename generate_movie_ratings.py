from __future__ import annotations

import csv
import random
from pathlib import Path


BASE_ROWS = [
    (1, "Inception", 5),
    (1, "Interstellar", 4),
    (2, "Inception", 4),
    (2, "The Dark Knight", 5),
    (3, "Interstellar", 5),
    (3, "Inception", 3),
    (3, "The Dark Knight", 4),
]


MOVIES = [
    "Avatar",
    "Avengers: Endgame",
    "Avatar: The Way of Water",
    "Titanic",
    "Star Wars",
    "The Shawshank Redemption",
    "The Godfather",
    "The Dark Knight",
    "Pulp Fiction",
    "Forrest Gump",
    "The Lord of the Rings: The Return of the King",
    "The Lord of the Rings: The Fellowship of the Ring",
    "The Lord of the Rings: The Two Towers",
    "Jurassic Park",
    "Jaws",
    "E.T. the Extra-Terrestrial",
    "The Lion King",
    "Toy Story",
    "Toy Story 3",
    "Toy Story 4",
    "Back to the Future",
    "The Matrix",
    "Inception",
    "Interstellar",
    "Gladiator",
    "The Silence of the Lambs",
    "Saving Private Ryan",
    "Schindler's List",
    "The Green Mile",
    "Fight Club",
    "The Prestige",
    "Parasite",
    "Spirited Away",
    "Whiplash",
    "Coco",
    "Inside Out 2",
    "Barbie",
    "Black Panther",
    "Spider-Man: No Way Home",
    "Top Gun: Maverick",
    "Frozen",
    "Frozen 2",
    "The Avengers",
    "Avengers: Infinity War",
    "The Super Mario Bros. Movie",
    "Harry Potter and the Deathly Hallows: Part 2",
    "Star Wars: The Force Awakens",
    "The Lion King (2019)",
    "Deadpool & Wolverine",
    "The Dark Knight Rises",
    "Back to the Future Part II",
    "Mad Max: Fury Road",
    "The Batman",
    "Oppenheimer",
    "Dune: Part Two",
]


USER_PROFILE = {
    1: {"scifi": 1.2, "epic": 1.0, "animation": -0.4, "action": 0.4},
    2: {"scifi": 0.3, "epic": 1.1, "animation": 0.8, "action": -0.2},
    3: {"scifi": 1.0, "epic": 0.2, "animation": -0.3, "action": 1.0},
    4: {"scifi": -0.3, "epic": 0.8, "animation": 1.1, "action": -0.1},
    5: {"scifi": 0.7, "epic": 0.5, "animation": 0.1, "action": 1.0},
    6: {"scifi": -0.2, "epic": 1.0, "animation": 0.5, "action": 0.2},
    7: {"scifi": 0.9, "epic": 0.4, "animation": -0.2, "action": 0.7},
    8: {"scifi": 0.1, "epic": -0.2, "animation": 1.2, "action": -0.4},
    9: {"scifi": 0.6, "epic": 0.9, "animation": 0.0, "action": 0.5},
    10: {"scifi": -0.4, "epic": 0.3, "animation": 1.0, "action": -0.3},
    11: {"scifi": 1.1, "epic": 0.1, "animation": -0.5, "action": 0.3},
    12: {"scifi": 0.0, "epic": 1.2, "animation": -0.1, "action": 0.9},
}


def movie_tags(movie: str) -> set[str]:
    tags = set()

    sci_fi_titles = {
        "Avatar",
        "Avatar: The Way of Water",
        "Star Wars",
        "The Matrix",
        "Inception",
        "Interstellar",
        "E.T. the Extra-Terrestrial",
        "Back to the Future",
        "Back to the Future Part II",
        "Star Wars: The Force Awakens",
        "Dune: Part Two",
    }
    epic_titles = {
        "Titanic",
        "The Godfather",
        "The Lord of the Rings: The Return of the King",
        "The Lord of the Rings: The Fellowship of the Ring",
        "The Lord of the Rings: The Two Towers",
        "Schindler's List",
        "Gladiator",
        "Oppenheimer",
    }
    animation_titles = {
        "The Lion King",
        "Toy Story",
        "Toy Story 3",
        "Toy Story 4",
        "Frozen",
        "Frozen 2",
        "Coco",
        "Inside Out 2",
        "Spirited Away",
        "The Super Mario Bros. Movie",
        "The Lion King (2019)",
    }
    action_titles = {
        "The Dark Knight",
        "The Dark Knight Rises",
        "Avengers: Endgame",
        "Avengers: Infinity War",
        "The Avengers",
        "Black Panther",
        "Spider-Man: No Way Home",
        "Top Gun: Maverick",
        "Deadpool & Wolverine",
        "Mad Max: Fury Road",
        "The Batman",
        "Jurassic Park",
        "Jaws",
    }

    if movie in sci_fi_titles:
        tags.add("scifi")
    if movie in epic_titles:
        tags.add("epic")
    if movie in animation_titles:
        tags.add("animation")
    if movie in action_titles:
        tags.add("action")

    return tags


def clamp_rating(value: float) -> int:
    return max(1, min(5, round(value)))


def generate_rating(user_id: int, movie: str, rng: random.Random) -> int:
    base = 3.2
    profile_index = ((user_id - 1) % len(USER_PROFILE)) + 1
    profile = USER_PROFILE[profile_index]
    tags = movie_tags(movie)

    if "scifi" in tags:
        base += profile["scifi"]
    if "epic" in tags:
        base += profile["epic"]
    if "animation" in tags:
        base += profile["animation"]
    if "action" in tags:
        base += profile["action"]

    if movie in {"Inception", "Interstellar", "The Dark Knight", "The Shawshank Redemption", "The Godfather", "The Lord of the Rings: The Return of the King"}:
        base += 0.6

    base += rng.uniform(-0.8, 0.8)
    return clamp_rating(base)


def build_rows() -> list[tuple[int, str, int]]:
    rng = random.Random(65)
    rows = list(BASE_ROWS)

    for user_id in range(1, 26):
        user_movies = rng.sample(MOVIES, 20)
        for movie in user_movies:
            rows.append((user_id, movie, generate_rating(user_id, movie, rng)))

    rows.sort(key=lambda row: (row[0], row[1]))
    return rows


def write_csv(rows: list[tuple[int, str, int]], output_path: Path) -> None:
    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["user", "movie", "rating"])
        writer.writerows(rows)


def main() -> None:
    output_path = Path(__file__).resolve().parent / "movie_rating.csv"
    rows = build_rows()
    write_csv(rows, output_path)
    print(f"Wrote {len(rows)} rows to {output_path.name}")


if __name__ == "__main__":
    main()