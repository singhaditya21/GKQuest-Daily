"""Compile explicitly approved cards into the public iPhone edition."""
import argparse
import datetime as dt
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
IST = ZoneInfo("Asia/Kolkata")
HOSTS = {"www.isro.gov.in", "www.pib.gov.in", "www.nasa.gov", "science.nasa.gov",
         "www.fide.com", "www.icc-cricket.com"}
TOPICS = {"Space", "Science", "Geography", "India", "Technology", "Sports",
          "World affairs", "Economics", "Nature", "Environment", "Music", "Awards"}


def trusted(url):
    link = urlsplit(url)
    return (link.scheme == "https" and link.netloc in HOSTS and link.path.startswith("/")
            and len(url) <= 480 and url.isascii() and not any(c.isspace() for c in url)
            and not link.fragment and "\\" not in url)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def clean(text, limit):
    return (isinstance(text, str) and 0 < len(text) <= limit and text == text.strip()
            and text.isprintable() and not re.search(r"[<>]|https?:|www\.|@", text, re.I))


def compile_feed(files, today):
    """One publication can span many days of reports. Never re-date an old report."""
    all_items, seen, prompts = [], set(), set()
    latest = None
    for file in sorted(files):
        batch = json.loads(file.read_text(encoding="utf-8"))
        publication = dt.date.fromisoformat(batch["published"])
        revision = batch["revision"]
        check(batch.get("status") == "approved" and publication <= today, f"Not ready: {file}")
        check(type(revision) is int and 1 <= revision <= 999, "Invalid revision")
        key = (publication, revision)
        check(latest is None or key > latest, "Editions must be strictly ordered")
        latest = key
        check(batch["stories"], "Empty edition")
        for story in batch["stories"]:
            source, topic = story["source"], story["topic"]
            date = dt.date.fromisoformat(story["date"])
            slug = story["key"]
            check(re.fullmatch("[a-z0-9-]{2,48}", slug), f"Invalid key {slug}")
            check(topic in TOPICS and trusted(source), f"Invalid source or topic for {slug}")
            check(0 <= (publication - date).days <= 13, f"Outdated or future report {slug}")
            check(story["cards"], f"No cards for {slug}")
            for level, prompt, options, why in story["cards"]:
                check(type(level) is int and 1 <= level <= 5, f"Invalid band {slug}")
                uid = f"edition-{date}-{slug}-{level}"
                choices = options.split("|")
                check(len(choices) == 4 and all(clean(c, 80) for c in choices)
                      and len({c.casefold() for c in choices}) == 4, f"Invalid answers {uid}")
                check(clean(prompt, 200) and prompt.endswith("?") and clean(why, 360),
                      f"Invalid text {uid}")
                normal = " ".join(prompt.casefold().split())
                check(uid not in seen and normal not in prompts, f"Duplicate card {uid}")
                seen.add(uid)
                prompts.add(normal)
                all_items.append(dict(id=uid, level=level, date=str(date), topic=topic,
                                      source=source, prompt=prompt, choices=choices, explanation=why))
    check(latest is not None, "No approved editions")
    publication, revision = latest
    ordered = sorted(all_items, key=lambda q: q["date"], reverse=True)
    # Keep at most 100 per level. One prolific band cannot displace the others.
    by_level = []
    for level in range(1, 6):
        fresh = [q for q in ordered if q["level"] == level
                 and 0 <= (publication - dt.date.fromisoformat(q["date"])).days <= 13]
        check(len(fresh) >= 3, f"Need at least three recent cards in band {level}")
        by_level.extend(fresh[:100])
    return dict(schema=1, published=str(publication), revision=revision, items=by_level)


def encode(feed):
    result = (json.dumps(feed, ensure_ascii=False, indent=2) + "\n").encode()
    check(len(result) <= 750000, "Feed too large")
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    feed = compile_feed((ROOT / "approved").glob("*.json"), dt.datetime.now(IST).date())
    output = encode(feed)
    path = ROOT / "latest.json"
    if args.check:
        check(path.read_bytes() == output, "Run python3 publish.py")
    else:
        if path.exists() and path.read_bytes() != output:
            old = json.loads(path.read_bytes())
            check((feed["published"], feed["revision"]) > (old["published"], old["revision"]),
                  "Bump the edition revision or publication date")
            lookup = {row["id"]: row for row in old["items"]}
            for row in feed["items"]:
                check(lookup.get(row["id"], row) == row, "Use a new key for a corrected question")
        temp = path.with_suffix(".tmp")
        temp.write_bytes(output)
        temp.replace(path)
    print(f"{feed['published']} r{feed['revision']} · {len(feed['items'])} source-linked questions")


if __name__ == "__main__":
    main()
