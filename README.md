# WebFlyx

A collection of movie titles, classics, and memorable quotes.

## Contents

- `movies.csv`: The movie catalog (single source of truth for titles, directors, and years)
- `quotes/`: Memorable quotes from movies, one file per movie, with the movie title in the front matter
- `advert.md`: The WebFlyx advert

## Validation

A CI workflow checks that every quote file references a movie present in `movies.csv`. Run it locally with:

```sh
python3 scripts/validate.py
```
