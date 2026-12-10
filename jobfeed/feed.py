
"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""

import json
import re
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode


CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    """Load job posts from a JSON file."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    """Normalize city names and handle common aliases."""
    c = city.strip().casefold()
    return CITY_ALIASES.get(c, c.title())


def min_years(experience):
    """Return the minimum years of experience accepted."""
    e = experience.lower()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    years = min_years(job["experience"])
    return years is not None and years <= 1


def normalize_url(url):
    """Remove tracking parameters from a job URL."""
    if not url:
        return ""

    parts = urlsplit(url)

    query_params = [
        (key, value)
        for key, value in parse_qsl(parts.query)
        if not key.casefold().startswith("utm_")
    ]

    normalized_query = urlencode(sorted(query_params))

    return urlunsplit((
        parts.scheme.casefold(),
        parts.netloc.casefold(),
        parts.path,
        normalized_query,
        ""
    ))


def dedupe(jobs):
    """Remove duplicate job posts using company, title, city and URL."""
    seen = set()
    out = []

    for job in jobs:
        key = (
            job["company"].casefold(),
            job["title"].casefold(),
            normalize_city(job["city"]),
            normalize_url(job.get("url"))
        )

        if key not in seen:
            seen.add(key)
            out.append(job)

    return out


def fresher_feed(jobs):
    """Return deduplicated jobs suitable for freshers."""
    return [
        dict(job, city=normalize_city(job["city"]))
        for job in dedupe(jobs)
        if is_fresher(job)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and role, then sort newest first."""

    if fresher_only:
        results = fresher_feed(jobs)
    else:
        results = [
            dict(job, city=normalize_city(job["city"]))
            for job in dedupe(jobs)
        ]

    if city or role_contains:
        results = [
            job for job in results
            if (
                not city
                or normalize_city(job["city"]) == normalize_city(city)
            )
            and (
                not role_contains
                or role_contains.casefold() in job["title"].casefold()
            )
        ]

    results = sorted(
        results,
        key=lambda job: job["posted_on"],
        reverse=True
    )

    return results
