# Job Feed for Freshers

A small Python job feed that cleans `data/jobs.json` (325 job posts) into a fresher-only feed, with a search API and a mobile-first web page.

**Live page:** https://sanchay-3011.github.io/Beep-Backend-Frontend-/

## Project structure

```
jobfeed/feed.py   cleaning, fresher filter, dedupe and search()
api/jobs.py       GET /jobs endpoint (Python standard library only)
index.html        mobile-first frontend with city filter and search
data/jobs.json    job posts
tests/            pytest tests
NOTES.md          what broke, what changed, what was left out
```

## Tests

```
pip install pytest
pytest -q
```

## Backend

`search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py` filters the cleaned feed by city (case-insensitive, understands aliases such as Bangalore/Bengaluru) and by text in the job title. Results are sorted newest first.

Run the API locally:

```
python api/jobs.py
```

Then open http://localhost:8000/jobs?city=Pune&q=analyst

| Query param    | Meaning                               | Default |
| -------------- | ------------------------------------- | ------- |
| `city`         | City name or alias                    | all     |
| `q`            | Text the job title contains           | none    |
| `fresher_only` | `false` to include experienced roles  | `true`  |

The response is a JSON list of jobs. `vercel.json` lets the API deploy to Vercel with no extra dependencies.

## Frontend

`index.html` is a single static page with no build step. It loads `data/jobs.json`, applies the same fresher, city and duplicate rules as the Python code, and lets you filter by city and search by title. Filters are kept in the URL so a filtered view can be shared.

Run locally:

```
python -m http.server 8080
```

Then open http://localhost:8080/
