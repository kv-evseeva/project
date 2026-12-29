import csv

DATA_PATH = "../data/source.csv"

def load_data():
    rows = []

    with open(DATA_PATH, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["type"].strip() != "Movie":
                continue
            duration = row["duration"].strip()
            if not duration.endswith("min"):
                continue
            try:
                minutes = int(duration.replace("min", "").strip())
                year = int(row["release_year"])
            except ValueError:
                continue
            if minutes <= 0:
                continue
            movie = {
                "title": row["title"],
                "country": row["country"].strip(),
                "year": year,
                "duration": minutes,
                "rating": row["rating"].strip()
            }
            rows.append(movie)
    return rows
