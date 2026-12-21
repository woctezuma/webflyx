# WebFlyx

A collection of movie titles, classics, and memorable quotes.

## Contents

- `movies.csv`: The movie catalog (single source of truth for titles, directors, and years)
- `quotes/`: Memorable quotes from movies, one file per movie, with the movie title in the front matter
- `advert.md`: The WebFlyx advert

## Validation

A CI workflow validates the catalog and the quote files. Run it locally with:

```sh
python3 scripts/validate.py
```

Errors (the script exits non-zero and CI fails):

- `movies.csv`: empty or duplicate titles, invalid or out-of-range years
- `quotes/`: no quote files, missing `movie:` front matter, or a reference to a movie not in `movies.csv`

Warnings (CI still passes):

- `movies.csv`: movies missing a director or year
- `movies.csv`: movies with no quote file in `quotes/`
