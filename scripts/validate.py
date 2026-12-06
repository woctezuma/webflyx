#!/usr/bin/env python3
"""Validate that every quote file references a movie in movies.csv."""

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_titles():
    with open(ROOT / "movies.csv", newline="", encoding="utf-8") as f:
        return {row["title"] for row in csv.DictReader(f)}


def quote_movie(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\nmovie:\s*(.+)\n---\n", text)
    return match.group(1).strip() if match else None


def main():
    titles = load_titles()
    errors = []
    quote_files = sorted((ROOT / "quotes").glob("*.md"))
    if not quote_files:
        errors.append("quotes/: no quote files found")
    for path in quote_files:
        movie = quote_movie(path)
        if movie is None:
            errors.append(f"{path.name}: missing 'movie:' front matter")
        elif movie not in titles:
            errors.append(f"{path.name}: movie {movie!r} not found in movies.csv")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        sys.exit(1)
    print(f"OK: {len(quote_files)} quote file(s) reference movies in movies.csv")


if __name__ == "__main__":
    main()
