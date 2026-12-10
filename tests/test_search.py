import json, threading, urllib.request
from http.server import HTTPServer

from jobfeed.feed import load, search, fresher_feed, is_fresher, min_years

JOBS = load()


def test_fresher_feed_has_no_dupes_and_only_freshers():
    feed = fresher_feed(JOBS)
    keys = [(j["company"].lower(), j["title"].lower(), j["city"]) for j in feed]
    assert len(keys) == len(set(keys))
    assert all(is_fresher(j) for j in feed)
    assert all(min_years(j["experience"]) <= 1 for j in feed)


def test_search_city_alias_and_query_case_insensitive():
    a = search(JOBS, city="bangalore", role_contains="ANALYST")
    b = search(JOBS, city="Bengaluru", role_contains="analyst")
    assert a == b and a
    assert all(j["city"] == "Bengaluru" and "analyst" in j["title"].lower() for j in a)


def test_search_sorted_newest_first():
    res = search(JOBS)
    dates = [j["posted_on"] for j in res]
    assert dates == sorted(dates, reverse=True)


def test_search_fresher_only_false_includes_senior_posts():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))
    assert any(min_years(j["experience"]) >= 2 for j in search(JOBS, fresher_only=False))


def test_search_no_match_returns_empty():
    assert search(JOBS, city="Atlantis") == []


def test_http_endpoint():
    from api.jobs import handler
    srv = HTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        url = f"http://127.0.0.1:{srv.server_port}/jobs?city=Pune&q=analyst"
        body = json.loads(urllib.request.urlopen(url).read())
        assert body == search(JOBS, city="Pune", role_contains="analyst")
        assert body and all(j["city"] == "Pune" for j in body)
    finally:
        srv.shutdown()
