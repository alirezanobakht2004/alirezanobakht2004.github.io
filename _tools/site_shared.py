"""Render the public static portfolio from its professional content record."""
from argparse import ArgumentParser
from html import escape
import json
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "_content/portfolio.json").read_text(encoding="utf-8"))
PROFILE = DATA["profile"]
BASE = PROFILE["url"]
RESUME = PROFILE["resume"]
PROJECTS = {project["id"]: project for project in DATA["projects"]}
CASE_STUDIES = [project for project in DATA["projects"] if "route" in project]


def e(value):
    return escape(value, quote=True)


def prefix(route):
    return "../" * route.count("/")


def dates(role):
    return f'{role["start"]} - {role["end"]}'


def schema_for(route, title, description):
    person = {
        "@type": "Person",
        "@id": BASE + "#person",
        "name": PROFILE["name"],
        "url": BASE,
        "image": urljoin(BASE, PROFILE["photo"]),
        "sameAs": [PROFILE["linkedin"], PROFILE["github"]],
        "description": f'{PROFILE["role"]} | {PROFILE["support"]}',
        "knowsAbout": ["Technical Product Management", "Product Strategy", "Product Discovery", "Agile Delivery", "Scrum", "Jira", "Requirements Engineering", "Product Analytics", "C#/.NET", "Java", "Spring Boot", "React", "Next.js", "Software Architecture"],
        "worksFor": {"@type": "Organization", "name": DATA["experience"][0]["short"]},
        "jobTitle": DATA["experience"][0]["title"],
    }
    page = {
        "@type": "ProfilePage" if route in ("", "about.html") else "CreativeWork",
        "@id": urljoin(BASE, route) + "#page",
        "name": title,
        "description": description,
        "url": urljoin(BASE, route),
        "mainEntity" if route in ("", "about.html") else "author": {"@id": person["@id"]},
    }
    return json.dumps(
        {"@context": "https://schema.org", "@graph": [person, page]},
        ensure_ascii=False,
        separators=(",", ":"),
    ).replace("<", "\\u003c")


def head(route, title, description, css):
    url = urljoin(BASE, route)
    graph = schema_for(route, title, description)
    title = e(title)
    description = e(description)
    social = e(urljoin(BASE, PROFILE["social"]))
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" media="(prefers-color-scheme: light)" content="#f7f5ef">
  <meta name="theme-color" media="(prefers-color-scheme: dark)" content="#151e1b">
  <link rel="canonical" href="{e(url)}">
  <link rel="icon" href="{prefix(route)}assets/icons/favicon-32.png?v=3" type="image/png" sizes="32x32">
  <link rel="icon" href="{prefix(route)}assets/icons/favicon.svg?v=3" type="image/svg+xml" sizes="any">
  <link rel="stylesheet" href="{prefix(route)}css/{css}">
  <meta property="og:type" content="{'profile' if route in ('', 'about.html') else 'website'}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{e(url)}">
  <meta property="og:image" content="{social}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(PROFILE["name"] + ', ' + PROFILE["role"])}">
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json">{graph}</script>
</head>'''


def contact_links():
    return f'''<div class="contact-links">
      <a href="mailto:{e(PROFILE["email"])}">Email</a>
      <a href="{e(PROFILE["linkedin"])}">LinkedIn</a>
      <a href="{e(PROFILE["github"])}">GitHub</a>
    </div>'''


def header(route):
    p = prefix(route)
    paths = [
        ("Work", "work/index.html", route.startswith("work/") or route.startswith("hiro-")),
        ("Competencies", "competencies.html", route == "competencies.html"),
        ("Engineering", "engineering.html", route == "engineering.html"),
        ("Experience", "experience.html", route == "experience.html"),
        ("Workbench", "lab/index.html", route.startswith("lab/")),
        ("About", "about.html", route == "about.html"),
    ]
    links = "".join(
        f'<a href="{p}{target}"' + (' aria-current="page"' if current else '') + f'>{label}</a>'
        for label, target, current in paths
    )
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="shell header-inner">
    <a class="brand" href="/" aria-label="{e(PROFILE["name"])} home"><span class="brand-mark" aria-hidden="true">AN</span><span>{e(PROFILE["name"])}</span></a>
    <nav class="main-nav" aria-label="Main navigation">{links}</nav>
    <a class="header-resume" href="{p}{RESUME}.html">Resume <span aria-hidden="true">↗</span></a>
    <details class="mobile-nav">
      <summary>Menu</summary>
      <nav aria-label="Main navigation">{links}</nav>
    </details>
  </div>
</header>'''


def footer():
    return f'''<footer class="shell footer">
  <span>{e(PROFILE["name"])}</span>
  <a href="/#contact">Contact</a>
</footer>'''


def site_page(route, title, description, body):
    return f'''{head(route, title, description, "portfolio.css")}
<body>
{header(route)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''
