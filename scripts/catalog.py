"""Render the 2026 GitHub indexes from the two CSV files. Standard library only."""

import argparse
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAPERS = ROOT / "papers"
TOPICS = {
    "LLM": ("Private language model inference", "Transformers, decoding, expert routing and retrieval"),
    "Inference": ("Secure inference", "Encrypted networks, decision trees, compilers and accelerators"),
    "Systems": ("Confidential serving", "Trusted hardware, distributed serving and split inference"),
    "Training": ("Secure training", "Encrypted training, multi-party computation and fine-tuning"),
    "Federated": ("Federated learning", "Secure aggregation, distributed privacy and client updates"),
    "DP": ("Private learning", "Differential privacy, optimization, accounting and auditing"),
    "Generation": ("Private generation", "Private language models, synthesis and alignment"),
    "Verification": ("Verifiable ML", "Zero-knowledge proofs, auditability and proof soundness"),
    "Leakage": ("Privacy leakage", "Model extraction, gradient inversion and membership inference"),
}


def read_csv(name):
    with (PAPERS / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def validate(papers, venues):
    names = {v["venue"] for v in venues}
    if len(names) != len(venues):
        raise ValueError("Duplicate venue")
    seen = set()
    for i, row in enumerate(papers, 2):
        if None in row or None in row.values() or any(not row.get(k) for k in ("title", "focus", "venue", "url", "topic")):
            raise ValueError(f"Incomplete or malformed paper on line {i}")
        if row["venue"] not in names or row["topic"] not in TOPICS:
            raise ValueError(f"Unknown venue or topic on line {i}")
        key = re.sub(r"\W+", "", row["title"].casefold())
        if key in seen or row["url"] in seen:
            raise ValueError(f"Duplicate paper on line {i}")
        seen.update((key, row["url"]))
    urls = [v["program"] for v in venues]
    urls.extend(p[k] for p in papers for k in ("url", "extra") if p[k])
    for url in urls:
        if urlsplit(url).scheme != "https" or not urlsplit(url).hostname or re.search(r"[\s|()]", url):
            raise ValueError(f"Invalid link {url!r}")


def anchor(name):
    return name.lower().replace("&", "").replace(" ", "-")


def link(p, show_focus=False):
    title = re.sub(r"([\[\]|])", r"\\\1", p["title"])
    text = f'[{title}]({p["url"]})'
    if show_focus:
        text += f'<br>{p["focus"]}'
    if p["extra"]:
        label = {"openreview.net": "OpenReview", "eprint.iacr.org": "ePrint",
                 "github.com": "Code"}.get(urlsplit(p["extra"]).hostname, "Resource")
        text += f' · [{label}]({p["extra"]})'
    return text


def render(papers, venues):
    counts = Counter(p["venue"] for p in papers)
    topics = Counter(p["topic"] for p in papers)
    groups = defaultdict(list)
    for v in venues:
        groups[v["area"]].append(v["venue"])
    stats = f"**{len(papers)} papers** · **{len(topics)} topics** · **{len(counts)} venues**"
    home = ["## 2026 collection", "", f"{stats} · [CSV](papers/2026.csv) · [Selection criteria](CONTRIBUTING.md#selection-criteria)",
            "", "| Topic | Research focus | Papers |", "| :--- | :--- | ---: |"]
    by_topic = ["# 2026 papers by topic", "",
                "[Home](../README.md) · [By venue](venues.md) · [Tools](../RESOURCES.md) · [CSV](2026.csv)", "",
                "Follow a paper title to read it, or select a venue to see its program and the other papers accepted there.",
                "", " · ".join(f"[{name}](#{anchor(name)})" for name, _ in TOPICS.values())]
    for key, (name, desc) in TOPICS.items():
        home.append(f"| [{name}](papers/2026.md#{anchor(name)}) | {desc} | {topics[key]} |")
        by_topic.extend(["", f"## {name}", "", f"**{topics[key]} papers** · {desc} · [All topics](#2026-papers-by-topic)", "",
                         "| Paper and focus | Venue |", "| :--- | :--- |"])
        for p in papers:
            if p["topic"] == key:
                v = p["venue"]
                by_topic.append(f'| {link(p, show_focus=True)} | [{v}](venues.md#{anchor(v)}) |')

    home.extend(["", "### Browse by venue", ""])
    by_venue = ["# 2026 papers by venue", "",
                "[Home](../README.md) · [By topic](2026.md) · [Tools](../RESOURCES.md) · [CSV](2026.csv)", "",
                "Select a topic to compare papers across venues. Each venue links to its official program or proceedings. "
                "LUTHE and NetFED link to their MICRO sessions.", ""]
    for page, prefix in ((home, "papers/venues.md"), (by_venue, "")):
        page.extend(["| Area | Venues | Papers |", "| :--- | :--- | ---: |"])
        for area, names in groups.items():
            links = " · ".join(f"[{v}]({prefix}#{anchor(v)}) ({counts[v]})" for v in names)
            page.append(f"| {area} | {links} | {sum(counts[v] for v in names)} |")
    home.extend(["", "Updated 13 December 2026. Counts include each selected paper once, regardless of presentation format."])
    for v in venues:
        name = v["venue"]
        total = counts[name]
        label = "paper" if total == 1 else "papers"
        by_venue.extend(["", f"## {name}", "",
                         f'**{total} {label}** · [{name} 2026 program]({v["program"]}) · [All venues](#2026-papers-by-venue)', "",
                         "| Paper | Topic |", "| :--- | :--- |"])
        entries = (p for p in papers if p["venue"] == name)
        for p in sorted(entries, key=lambda p: p["title"].casefold()):
            topic = TOPICS[p["topic"]][0]
            by_venue.append(f"| {link(p)} | [{topic}](2026.md#{anchor(topic)}) |")
    readme = ROOT / "README.md"
    start, end = "<!-- catalog -->", "<!-- /catalog -->"
    before, section = readme.read_text(encoding="utf-8").split(start)
    _, after = section.split(end)
    return {readme: before + start + "\n" + "\n".join(home) + "\n" + end + after,
            PAPERS / "2026.md": "\n".join(by_topic) + "\n",
            PAPERS / "venues.md": "\n".join(by_venue) + "\n"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if a generated page is missing or stale")
    args = parser.parse_args()
    papers, venues = read_csv("2026.csv"), read_csv("venues.csv")
    validate(papers, venues)
    for path, content in render(papers, venues).items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Run python3 scripts/catalog.py to update {path.name}")
        else:
            path.write_text(content, encoding="utf-8")
    print(f"{len(papers)} papers, {len(venues)} venues, {len(TOPICS)} topics")


if __name__ == "__main__":
    main()
