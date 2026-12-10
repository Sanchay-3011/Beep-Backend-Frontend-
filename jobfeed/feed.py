"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, os, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

DEFAULT_DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "jobs.json")


def load(path=None):
    with open(path or DEFAULT_DATA, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    c = " ".join((city or "").split())
    return CITY_ALIASES.get(c.lower(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1


def _norm(text):
    return " ".join((text or "").split()).lower()


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city), ignoring case,
    whitespace and city aliases. Keeps the first occurrence."""
    seen, out = set(), []
    for j in jobs:
        k = (_norm(j.get("company")), _norm(j.get("title")), normalize_city(j.get("city")).lower())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    # Filter first, then dedupe: otherwise a senior post with the same company/title/city
    # can knock a genuine fresher post out of the feed.
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe([j for j in jobs if is_fresher(j)])]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter the cleaned feed by city (alias/case-insensitive) and a case-insensitive
    substring of the title. Returns jobs sorted newest first."""
    if fresher_only:
        pool = fresher_feed(jobs)
    else:
        pool = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if city and city.strip():
        want = normalize_city(city)
        pool = [j for j in pool if j["city"] == want]
    if role_contains and role_contains.strip():
        q = _norm(role_contains)
        pool = [j for j in pool if q in _norm(j.get("title"))]
    return sorted(pool, key=lambda j: j.get("posted_on") or "", reverse=True)
