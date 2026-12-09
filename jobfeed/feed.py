"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path: str ="data/jobs.json") -> list[dict]:
    with open(path) as f:
        return json.load(f)

def normalize_city(city: str) -> str:
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience: str) -> int | None:
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job: dict) -> bool:
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs: list[dict]) -> list[dict]:
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (j["company"].lower(), j["title"].lower(), j["city"].lower())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs: list[dict]) -> list[dict]:
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs: str | list[dict] = "data/jobs.json", city: str = None, role_contains: str = None, fresher_only: bool = True) -> list[dict]:
    """Filter deduplicated jobs by fresher status, normalized city, and role title (newest first)."""
    items = load(jobs) if isinstance(jobs, str) else jobs
    target_city = normalize_city(city) if city else None
    query = role_contains.strip().lower() if role_contains else None

    results = [
        dict(j, city=norm_city)
        for j in dedupe(items)
        if (not fresher_only or is_fresher(j))
        and (norm_city := normalize_city(j["city"]))
        and (not target_city or norm_city == target_city)
        and (not query or query in j["title"].lower())
    ]
    return sorted(results, key=lambda j: j.get("posted_on", ""), reverse=True)
