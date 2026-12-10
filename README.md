# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Backend track
- `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py`
- Run the API locally: `python api/jobs.py` then open `http://localhost:8000/jobs?city=Pune&q=analyst`
- Query params: `city`, `q` (title contains), `fresher_only` (default `true`). Returns a JSON list, newest first.
- Deploy: `vercel` from the repo root (`vercel.json` maps `/jobs` to `api/jobs.py`). No dependencies.

## Frontend track
- `index.html`: mobile-first fresher feed with a city filter and title search. Static, no build step.
- Run locally: `python -m http.server 8080` then open `http://localhost:8080/`
- Deploys as-is to GitHub Pages, Netlify or Vercel (on Vercel it sits at `/`, the API at `/jobs`).
