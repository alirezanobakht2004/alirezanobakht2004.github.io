"""Check generated public routes, assets, fragments, metadata and resume references."""
from collections import Counter
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
import json
import re
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

from build_site import BASE, DATA, PAGES, RESUME, ROOT
from operations import BACKLOG_CSV
from product import CAPABILITIES, PRODUCT


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
        self.downloads = []
        self.canonicals = []
        self.images = []
        self.headings = 0

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "h1":
            self.headings += 1
        if tag == "img":
            assert attrs.get("alt") is not None, "Image lacks alt text"
            self.images.append(attrs["src"])
        if tag in ("link", "a") and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs["href"])
        if tag == "a" and "download" in attrs:
            self.downloads.append(attrs["href"])


def target(source, href):
    url = urlsplit(href)
    if url.scheme or url.netloc:
        return None, ""
    if not url.path:
        return source, unquote(url.fragment)
    path = unquote(url.path)
    dest = ROOT / path.lstrip("/") if path.startswith("/") else source.parent / path
    dest = dest.resolve()
    assert dest == ROOT or ROOT in dest.parents, (source, href)
    if dest.is_dir():
        dest /= "index.html"
    return dest, unquote(url.fragment)


def check_content():
    assert len(PAGES) == len(set(PAGES)), "Duplicate public route"
    profile = DATA["profile"]
    for key in ("name", "role", "summary", "email", "url", "resume"):
        assert profile.get(key), f"Missing profile field {key}"
    assert profile["role"] == "Technical Product Manager & Backend Engineer"
    assert [stack["id"] for stack in DATA["engineeringStacks"]] == ["dotnet", "java", "react"]
    assert all(stack["evidence"] for stack in DATA["engineeringStacks"])
    for collection in ("experience", "projects", "labs"):
        entries = DATA[collection]
        identifiers = [item["id"] for item in entries]
        assert len(identifiers) == len(set(identifiers)), collection
        assert all(re.fullmatch(r"[a-z][a-z0-9-]*", key) for key in identifiers), collection
        for item in entries:
            if "route" in item:
                assert re.fullmatch(r"(?:work/|lab/)?[a-z][a-z0-9-]*\.html", item["route"]), item["route"]
    domains = CAPABILITIES["domains"]
    pillars = CAPABILITIES["pillars"]
    assert len({entry["id"] for entry in domains}) == len(domains) == 20
    assert {entry["number"] for entry in domains} == set(range(1, 21))
    assert len({entry["id"] for entry in pillars}) == len(pillars) == 8
    assert {entry["pillar"] for entry in domains} == {entry["id"] for entry in pillars}
    expected_groups = [{1, 2, 3}, {4, 5, 6}, {7, 8, 9, 20}, {15, 16, 17}, {18}, {10, 11}, {12, 13, 14}, {19}]
    assert [{entry["number"] for entry in domains if entry["pillar"] == pillar["id"]} for pillar in pillars] == expected_groups
    assert all(entry["statement"] and entry["route"] and entry["methods"] and entry["evidenceType"] for entry in domains)
    stages = ["Market and customer", "Strategy", "Discovery", "Requirements", "Prioritization", "Roadmap", "Design", "Architecture", "Development", "Agile delivery", "Release", "Measurement", "Improvement"]
    assert [entry[0] for entry in CAPABILITIES["lifecycle"]] == stages
    assert [label for label, _ in DATA["resumeCompetencies"]] == [
        "Product Strategy & Discovery", "Agile & Product Operations", "Requirements & Product Design",
        "Analytics & Business", "Stakeholder Management & Leadership", "Engineering & Technical Product Management",
    ]
    decisions = DATA["selectedDecisions"]
    assert len({item["id"] for item in decisions}) == len({item["lens"] for item in decisions}) == len(decisions) == 4
    assert {item["id"] for item in decisions} <= {item["id"] for item in DATA["projects"] if "route" in item}
    assert len({entry["id"] for entry in PRODUCT["flagship"]}) == len(PRODUCT["flagship"])
    for section in PRODUCT["flagship"]:
        if "rows" in section:
            assert all(len(row) == len(section["headers"]) for row in section["rows"]), section["id"]
        if example := section.get("secondary"):
            assert example["caption"] and all(len(row) == len(example["headers"]) for row in example["rows"]), section["id"]
    backlog = PRODUCT["backlog"]
    assert 12 <= len(backlog) <= 18
    assert [row["id"] for row in backlog] == list(range(1, len(backlog) + 1))
    by_id = {row["id"]: row for row in backlog}
    for row in backlog:
        assert row["acceptance"] and row["release"] and row["scope"]
        assert all(dep in by_id and dep != row["id"] for dep in row["dependencies"]), row["id"]
        if row["parent"]:
            assert row["parent"] < row["id"] and by_id[row["parent"]]["type"] == "Epic", row["id"]
    previous_start = None
    for entry in DATA["experience"]:
        start = datetime.strptime(entry["start"], "%b %Y")
        if entry["end"] != "Present":
            assert start <= datetime.strptime(entry["end"], "%b %Y"), entry["id"]
        assert previous_start is None or start <= previous_start, "Experience order"
        previous_start = start
    for item in DATA["projects"]:
        assert item["type"] in {"Professional work", "Portfolio project", "Independent portfolio project", "Engineering evidence", "Personal project"}, item["id"]
        if "route" in item:
            for key in ("role", "stack", "problem", "constraints", "decision", "contribution", "artifact", "outcome", "measure"):
                assert item.get(key), (item["id"], key)
    for item in DATA["labs"]:
        assert item["type"] == "Independent product exercise" and item["sections"], item["id"]


def main():
    check_content()
    pages = {}
    routes = [page or "index.html" for page in PAGES] + ["404.html"]
    listed = ElementTree.parse(ROOT / "sitemap.xml").getroot()
    assert [item[0].text for item in listed] == [BASE + page for page in PAGES]
    assert BASE + "sitemap.xml" in (ROOT / "robots.txt").read_text(encoding="utf-8")
    for route in routes:
        path = ROOT / route
        source = path.read_text(encoding="utf-8")
        page = Page()
        page.feed(source)
        assert page.headings == 1, route
        assert max(Counter(page.ids).values(), default=0) <= 1, route
        expected = BASE if route == "index.html" else BASE + route
        assert page.canonicals == [expected], route
        schema = source.split('<script type="application/ld+json">', 1)[1].split("</script>", 1)[0]
        person = json.loads(schema)["@graph"][0]
        profile = DATA["profile"]
        assert person["@type"] == "Person" and person["description"] == f'{profile["role"]} | {profile["support"]}', route
        expected_topics = {"Product Strategy", "Jira", "Scrum", "C#/.NET", "Java", "Spring Boot", "React", "Next.js"}
        assert expected_topics <= set(person["knowsAbout"]), route
        assert person["jobTitle"] == DATA["experience"][0]["title"], route
        assert not re.search(r"pursuing technical product|aspiring product manager|transitioning into management", source, re.I), route
        pages[path] = page

    competencies = pages[ROOT / "competencies.html"]
    assert {entry["id"] for entry in CAPABILITIES["domains"] + CAPABILITIES["pillars"]} <= set(competencies.ids)
    homepage = pages[ROOT / "index.html"]
    assert {"experience", "skills", "projects", "product-decisions", "operations", "product-analytics", "product", "education", "resume", "contact"} <= set(homepage.ids)
    assert {f'engineering.html#{stack["id"]}' for stack in DATA["engineeringStacks"]} <= set(homepage.links)
    assert DATA["profile"]["photo"] in homepage.images
    for story in DATA["practiceStories"]:
        assert story["id"] in homepage.ids and story["route"] in homepage.links
    work = pages[ROOT / "work/index.html"]
    assert {"decisions", *(f'evidence-{item["id"]}' for item in DATA["selectedDecisions"])} <= set(work.ids)
    downloads = set()
    for path, page in pages.items():
        for href in page.links + page.images:
            dest, fragment = target(path, href)
            if dest is not None:
                assert dest.is_file(), (path, href)
                if fragment and dest in pages:
                    assert fragment in pages[dest].ids, (path, href)
        for href in page.downloads:
            downloads.add(target(path, href)[0])
    assert downloads == {ROOT / (RESUME + ".pdf"), ROOT / "lab/erp-approval-brief.txt", ROOT / BACKLOG_CSV}
    assert (ROOT / (RESUME + ".txt")).is_file()
    assert (ROOT / "assets/images/social-preview.png").is_file()
    for name in ("dotnet-backend", "java-spring-boot-backend"):
        old = ROOT / f"assets/resumes/alireza-nobakht-{name}-resume"
        assert not old.with_suffix(".pdf").exists()
        alias = old.with_suffix(".html").read_text(encoding="utf-8")
        assert 'name="robots" content="noindex"' in alias
        assert f"url={Path(RESUME).name}.html" in alias
    print(f"Checked {len(routes)} routes, canonical URLs, schema, sitemap, assets, legacy redirects and unified PDF.")


if __name__ == "__main__":
    main()
