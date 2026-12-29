"""Collect from fixed official sources. Output is always a draft for an editor."""
import datetime as dt
from email.utils import parsedate_to_datetime
from html import unescape
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urljoin
import xml.etree.ElementTree as ET

from publish import IST, ROOT, trusted

PIB = "https://www.pib.gov.in/AllRelease.aspx?reg=3&lang=1"
ISRO = "https://www.isro.gov.in/ISRO_EN/index.html"
NASA = "https://www.nasa.gov/feed/"
FIDE = "https://www.fide.com/feed/"


def download(url):
    if not trusted(url):
        raise ValueError("Untrusted source")
    # No redirects, no user input in the command line, no saved site cookies.
    result = subprocess.run(
        ["curl", "-fsS", "--max-time", "25", "--max-filesize", "5000000",
         "--retry", "1", "--proto", "=https", "--", url],
        capture_output=True, timeout=58, check=True)
    return result.stdout.decode("utf-8-sig", errors="replace")


def title(text):
    return " ".join(unescape(re.sub(r"<[^>]*>", "", text)).split())


def rss(xml):
    if re.search(r"<!DOCTYPE|<!ENTITY", xml, re.I):
        raise ValueError("Unsupported feed")
    for item in ET.fromstring(xml).findall("./channel/item"):
        try:
            day = parsedate_to_datetime(item.findtext("pubDate", "")).astimezone(IST).date()
        except (ValueError, TypeError):
            continue
        yield (day, title(item.findtext("title", "")), item.findtext("link", "").strip())


def pib(html):
    pattern = (r"""href=['"]/PressReleseDetail\.aspx\?PRID=(\d+)['"][^>]*>([^<]+)</a>"""
               r"""\s*<span[^>]*>\s*Posted on:\s*(\d{1,2} \w+ \d{4})""")
    for key, heading, day in re.findall(pattern, html, re.I):
        yield (dt.datetime.strptime(day, "%d %b %Y").date(), title(heading),
               f"https://www.pib.gov.in/PressReleasePage.aspx?PRID={key}&lang=2&reg=48")


def isro(html):
    # The homepage may list a new release several days before the archive does.
    urls = re.findall(r'class="accordion-body"[^>]*>\s*<a href="([A-Za-z0-9_-]+\.html)"', html)
    for rel in list(dict.fromkeys(urls))[:4]:
        url = urljoin(ISRO, rel)
        try:
            page = download(url)
            heading = re.search(r"<title>(.*?)</title>", page, re.I | re.S)
            date = re.search(r"\b([A-Z][a-z]{2,8} \d{1,2}, 20\d\d)\b", title(page))
            if heading and date:
                yield (dt.datetime.strptime(date[1], "%B %d, %Y").date(),
                       title(heading[1].split("|")[0]), url)
        except (ValueError, subprocess.SubprocessError):
            continue


# Generate an editable draft only where a single matching entity is present.
# Alternatives are drawn from the same family, never from other downloaded text.
GROUPS = [
    ("Space", 2, "planet", ["Uranus", "Mars", "Jupiter", "Venus", "Neptune", "Mercury", "Saturn"]),
    ("India", 2, "city", ["Jaipur", "New Delhi", "Pune", "Mumbai", "Chennai", "Bengaluru", "Kolkata",
                          "Lucknow", "Hyderabad", "Bhopal", "Kochi", "Ahmedabad", "Patna"]),
    ("Geography", 3, "state", ["Gujarat", "Tamil Nadu", "Haryana", "West Bengal", "Assam", "Rajasthan",
                                "Maharashtra", "Karnataka", "Uttar Pradesh", "Odisha", "Madhya Pradesh"]),
    ("Sports", 3, "chess format", ["Rapid", "Blitz", "Classical", "Correspondence"]),
    ("Space", 3, "mission", ["Artemis III", "Chandrayaan-3", "Aditya-L1", "Gaganyaan", "Artemis II"]),
    ("World affairs", 4, "country", ["France", "Japan", "Australia", "Brazil", "Kenya", "China",
                                      "Canada", "Iceland", "Germany", "Nepal", "Italy", "Singapore"]),
]


def suggest(heading):
    if len(heading) > 155 or re.search(
        r"\b(death|attack|conflict|war|murder|violence|abuse|victims?|drugs?|killed|disaster|terrorism)\b",
        heading, re.I
    ):
        return None
    for topic, band, kind, candidates in GROUPS:
        matches = [c for c in candidates if re.search(r"\b" + re.escape(c) + r"\b", heading, re.I)]
        if len(matches) != 1:
            continue
        answer = matches[0]
        masked = re.sub(r"\b" + re.escape(answer) + r"\b", "____", heading, flags=re.I)
        if masked.count("____") != 1:
            continue
        others = [c for c in candidates if c.casefold() not in heading.casefold()]
        return dict(topic=topic, suggestedLevel=band,
                    prompt=f"Which {kind} completes this headline? {masked}",
                    choices=[answer] + others[:3])
    return None


def collect(today):
    known = {q["source"] for q in json.loads((ROOT / "latest.json").read_text())["items"]}
    seen = set()
    reports, status = [], {}
    for name, url, parse in [("PIB", PIB, pib), ("NASA", NASA, rss), ("ISRO", ISRO, isro),
                             ("FIDE", FIDE, rss)]:
        try:
            entries = list(parse(download(url)))
            if not entries:
                raise ValueError("No entries found")
            status[name] = {"parsed": len(entries), "recent": 0}
            for day, heading, url in entries:
                if not 0 <= (today - day).days <= 6 or not trusted(url) or len(heading) < 8:
                    continue
                status[name]["recent"] += 1
                normal = re.sub(r"\W+", "", heading.casefold())
                if url in known or normal in seen:
                    continue
                known.add(url)
                seen.add(normal)
                reports.append(dict(date=str(day), source=url, title=heading[:240], draft=suggest(heading)))
        except (ValueError, ET.ParseError, subprocess.SubprocessError) as exc:
            status[name] = {"error": type(exc).__name__}
    reports.sort(key=lambda r: (r["date"], bool(r["draft"])), reverse=True)
    result = dict(status="draft", collected=str(today), sources=status, leads=reports[:300])
    Path("review.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(status)
    print(len(result["leads"]), "new leads,", sum(bool(q["draft"]) for q in result["leads"]),
          "suggested questions. Check sources and rewrite before approval.")
    if not any(entry.get("recent") for entry in status.values()):
        raise SystemExit("All sources failed or stale. Last published edition unchanged.")


if __name__ == "__main__":
    collect(dt.datetime.now(IST).date())
