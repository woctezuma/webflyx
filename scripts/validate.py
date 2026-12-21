#!/usr/bin/env python3
"""Validate movies.csv and that every quote file references a movie in it."""

import csv
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIN_YEAR = 1888


def load_movies():
    with open(ROOT / "movies.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def quote_movie(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\nmovie:\s*(.+?)\n---\n", text)
    return match.group(1).strip() if match else None


def main():
    errors = []
    warnings = []
    titles = set()

    for row in load_movies():
        title = (row.get("title") or "").strip()
        director = (row.get("director") or "").strip()
        year = (row.get("year") or "").strip()
        if not title:
            errors.append("movies.csv: row with empty title")
            continue
        if title in titles:
            errors.append(f"movies.csv: duplicate title {title!r}")
        titles.add(title)
        if not director:
            warnings.append(f"movies.csv: {title!r} has no director")
        if not year:
            warnings.append(f"movies.csv: {title!r} has no year")
        else:
            try:
                year_num = int(year)
            except ValueError:
                errors.append(f"movies.csv: {title!r} has invalid year {year!r}")
            else:
                if not MIN_YEAR <= year_num <= date.today().year:
                    errors.append(
                        f"movies.csv: {title!r} has out-of-range year {year!r}"
                    )

    quoted = set()
    quote_files = sorted((ROOT / "quotes").glob("*.md"))
    if not quote_files:
        errors.append("quotes/: no quote files found")
    for path in quote_files:
        movie = quote_movie(path)
        if movie is None:
            errors.append(f"{path.name}: missing 'movie:' front matter")
        elif movie not in titles:
            errors.append(f"{path.name}: movie {movie!r} not found in movies.csv")
        else:
            quoted.add(movie)

    for title in sorted(titles - quoted):
        warnings.append(f"movies.csv: {title!r} has no quote file in quotes/")

    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        sys.exit(1)
    print(f"OK: {len(titles)} movie(s), {len(quote_files)} quote file(s)")


if __name__ == "__main__":
    main()
