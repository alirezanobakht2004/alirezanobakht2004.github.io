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
PAGES = ("", "about.html", *(project["route"] for project in CASE_STUDIES), RESUME + ".html")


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
        "knowsAbout": ["Technical Product Management", "C#/.NET", "Java", "Spring Boot", "REST APIs"],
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
  <meta name="theme-color" content="#101715">
  <link rel="canonical" href="{e(url)}">
  <link rel="icon" href="{prefix(route)}assets/icons/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{prefix(route)}css/{css}">
  <meta property="og:type" content="{'profile' if route in ('', 'about.html') else 'website'}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{e(url)}">
  <meta property="og:image" content="{social}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Alireza Nobakht, Technical Product Management">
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
        ("Work", p + "index.html#projects", route not in ("", "about.html")),
        ("About", p + "about.html", route == "about.html"),
        ("Experience", p + "index.html#experience", False),
        ("Contact", p + "index.html#contact", False),
    ]
    links = "".join(
        f'<a href="{target}"' + (' aria-current="true"' if current else '') + f'>{label}</a>'
        for label, target, current in paths
    )
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="shell header-inner">
    <a class="brand" href="{p}index.html">{e(PROFILE["name"])}</a>
    <nav class="main-nav" aria-label="Main navigation">{links}</nav>
    <a class="header-resume" href="{p}{RESUME}.html">Resume</a>
  </div>
</header>'''


def footer(route):
    return f'''<footer class="shell footer">
  <span>{e(PROFILE["name"])}</span>
  <a href="{prefix(route)}index.html#contact">Contact</a>
</footer>'''


def site_page(route, title, description, body):
    return f'''{head(route, title, description, "portfolio.css")}
<body>
{header(route)}
<main id="main">
{body}
</main>
{footer(route)}
</body>
</html>
'''


def education():
    return "".join(
        f'''<div><strong>{e(item["degree"])}</strong>
          <p>{e(item["institution"])}</p>
          <p class="muted">{e(item["date"])} · {e(item["detail"])}</p></div>'''
        for item in DATA["education"]
    )


def steps(project):
    if not project.get("diagram"):
        return ""
    return f'''<ol class="flow" aria-label="Workflow overview">
{''.join(f'<li><strong>{e(label)}</strong><span>{e(detail)}</span></li>' for label, detail in project["diagram"])}
</ol>'''


def home():
    highlights = "".join(
        f'''<article class="work-card">
  <p class="eyebrow">{e(project["category"])}</p>
  <h3><a href="{e(project["route"])}">{e(project["title"])}</a></h3>
  <p>{e(project["lede"])}</p>
  <p class="result">{e(project["proof"])}</p>
</article>'''
        for project in CASE_STUDIES[1:]
    )
    supporting = []
    for project in DATA["projects"]:
        if "route" in project:
            continue
        title = e(project["title"])
        if "url" in project:
            title = f'<a href="{e(project["url"])}">{title}</a>'
        supporting.append(f'<li><strong>{title}</strong><span>{e(project["lede"])}</span></li>')
    experience = "".join(
        f'''<article>
  <p class="period">{e(dates(role))}</p>
  <div><h3>{e(role["title"])}</h3>
  <p class="organization">{e(role["short"])}</p>
  <p>{e(role["web"])}</p></div>
</article>'''
        for role in DATA["experience"]
    )
    skills = "".join(
        f'<div><h3>{e(skill["label"])}</h3><p>{e(skill["items"])}</p><p>{e(skill["note"])}</p></div>'
        for skill in DATA["skills"]
    )
    value = "".join(
        f'<div><h3>{e(title)}</h3><p>{e(copy)}</p></div>' for title, copy in DATA["value"]
    )
    hiro = PROJECTS["hiro"]
    return site_page("", f'{PROFILE["name"]} | {PROFILE["title"]}', PROFILE["intake"], f'''
<section class="shell hero" id="home" aria-labelledby="hero-title">
  <div class="hero-copy">
    <p class="eyebrow">{e(PROFILE["name"])} · {e(PROFILE["role"])}</p>
    <h1 id="hero-title">{e(PROFILE["tagline"])}</h1>
    <p class="hero-lede">{e(PROFILE["intake"])}</p>
    <div class="actions">
      <a class="button primary" href="{RESUME}.pdf" download>Download resume</a>
      <a class="button secondary" href="#projects">Explore case studies</a>
      <a class="hero-link" href="{e(PROFILE["linkedin"])}">LinkedIn</a>
    </div>
  </div>
  <figure class="portrait">
    <img src="{e(PROFILE["photo"])}" width="1200" height="1200" alt="Portrait of {e(PROFILE["name"])}" fetchpriority="high">
    <figcaption>{e(PROFILE["location"])}</figcaption>
  </figure>
</section>
<section class="shell section" id="projects" aria-labelledby="projects-title">
  <div class="section-heading"><h2 id="projects-title">Selected work</h2></div>
  <article class="feature">
    <div class="feature-copy">
      <p class="eyebrow">{e(hiro["category"])}</p>
      <h3>{e(hiro["title"])}</h3>
      <p>{e(hiro["lede"])} My work covered backend contracts, permissions, and dashboard integration.</p>
      <a class="text-link" href="{e(hiro["route"])}">Read the Hiro case study <span aria-hidden="true">↗</span></a>
    </div>
    <div class="feature-diagram">{steps(hiro)}</div>
  </article>
  <div class="work-grid">{highlights}</div>
  <details class="additional">
    <summary>More engineering projects</summary>
    <ul>{''.join(supporting)}</ul>
  </details>
</section>
<section class="shell section" id="experience" aria-labelledby="experience-title">
  <div class="section-heading"><h2 id="experience-title">Experience</h2></div>
  <div class="timeline">{experience}</div>
</section>
<section class="shell section" id="product" aria-labelledby="value-title">
  <div class="section-heading"><h2 id="value-title">How I work on products</h2></div>
  <div class="skills-grid">{value}</div>
  <a class="text-link" href="about.html">More about my product direction</a>
</section>
<section class="shell section" id="skills" aria-labelledby="skills-title">
  <div class="section-heading"><h2 id="skills-title">Product and engineering capabilities</h2></div>
  <div class="skills-grid">{skills}</div>
  <div class="education" id="education"><h3>Education</h3><div class="education-grid">{education()}</div></div>
</section>
<section class="shell section" id="resume" aria-labelledby="contact-title">
  <div class="resume-callout" id="contact">
    <div><h2 id="contact-title">Let’s talk about your product</h2>
    <p>Open to technical product roles in enterprise software, platforms, and API-driven products.</p>
    {contact_links()}</div>
    <div class="actions">
      <a class="button primary" href="{RESUME}.pdf" download>Download resume</a>
      <a class="button secondary" href="{RESUME}.html">View resume</a>
    </div>
  </div>
</section>''')


def about():
    narrative = "".join(
        f'<section><h2>{e(title)}</h2><p>{e(copy)}</p></section>' for title, copy in DATA["about"]
    )
    return site_page("about.html", f'About {PROFILE["name"]} | Technical Product',
        "How Alireza Nobakht brings an engineering background to product requirements, scope, and delivery.", f'''
<div class="shell interior">
  <nav aria-label="Breadcrumb" class="breadcrumb"><a href="index.html">Home</a><span>About</span></nav>
  <header class="interior-header"><p class="eyebrow">{e(PROFILE["name"])}</p><h1>Engineering experience, product direction.</h1>
    <p class="hero-lede">I’m pursuing technical product roles after building enterprise software and tools for field teams.</p></header>
  <div class="interior-grid">
    <div class="story">{narrative}</div>
    <aside class="context">
      <h2>Education</h2>{education()}
      <a class="text-link" href="{RESUME}.html">View my resume</a>
    </aside>
  </div>
  <div class="detail-footer"><a class="button primary" href="index.html#projects">Explore the work</a>{contact_links()}</div>
</div>''')


def case_page(project):
    route = project["route"]
    p = prefix(route)
    technical = f'<section id="architecture"><h2>Technical implementation</h2><p>{e(project["solution"])}</p></section>'
    detail = "".join(
        f'<section id="{anchor}"><h2>{label}</h2><p>{e(project[field])}</p></section>'
        for anchor, label, field in [
            ("scope", "Problem", "problem"),
            ("requirements", "Requirements and constraints", "constraints"),
            ("contribution", "My contribution", "contribution"),
            ("decision", "Product and engineering decisions", "decision"),
        ]
    )
    extra = ""
    if project["id"] == "hiro":
        extra = '<p class="muted">The workflow diagram shows the product structure at a high level. The implementation is private.</p>'
    return site_page(route, f'{project["title"]} | {PROFILE["name"]}', project["lede"], f'''
<div class="shell interior">
  <nav aria-label="Breadcrumb" class="breadcrumb"><a href="{p}index.html">Home</a><a href="{p}index.html#projects">Work</a><span>Case study</span></nav>
  <header class="interior-header"><p class="eyebrow">{e(project["category"])}</p>
    <h1>{e(project["title"])}</h1><p class="hero-lede">{e(project["lede"])}</p>
  </header>
  <dl class="case-meta">
    <div><dt>Context</dt><dd>{e(project["type"])}</dd></div>
    <div><dt>My role</dt><dd>{e(project["role"])}</dd></div>
    <div><dt>Engineering</dt><dd>{e(project["stack"])}</dd></div>
  </dl>
  <div class="interior-grid">
    <div class="story">
      {detail}
      {technical}
      <section id="outcome"><h2>Outcome</h2><p>{e(project["outcome"])}</p></section>
    </div>
    <aside class="context">
      <h2>At a glance</h2><p>{e(project["proof"])}</p>
      {steps(project)}
      {extra}
    </aside>
  </div>
  <div class="detail-footer"><a class="button secondary" href="{p}index.html#projects">All case studies</a><a class="button primary" href="{p}{RESUME}.html">View resume</a></div>
</div>''')


def resume():
    route = RESUME + ".html"
    contact = f'''
      <li>{e(PROFILE["location"])}</li><li><a href="mailto:{e(PROFILE["email"])}">{e(PROFILE["email"])}</a></li>
      <li><a href="{e(PROFILE["linkedin"])}">LinkedIn</a></li>
      <li><a href="{e(PROFILE["github"])}">GitHub</a></li>
      <li class="print-only"><a href="{e(BASE)}">Portfolio</a></li>'''
    roles = []
    for role in DATA["experience"]:
        descriptions = [e(item) for item in role["resume"]]
        if case_id := role.get("case"):
            project = PROJECTS[case_id]
            case_url = e(urljoin(BASE, project["route"]))
            label = e(role["caseLabel"])
            descriptions[0] = descriptions[0].replace(label, f'<a href="{case_url}">{label}</a>', 1)
        roles.append(f'''<article class="entry">
  <div class="entry-heading"><h3>{e(role["title"])}</h3><span class="date">{e(dates(role))}</span></div>
  <p class="organization">{e(role["company"])}</p>{''.join(f'<p>{item}</p>' for item in descriptions)}
</article>''')
    projects = "".join(
        f'<article class="entry project"><h3>{e(PROJECTS[key]["title"])}</h3><p>{e(PROJECTS[key]["resume"])}</p></article>'
        for key in DATA["resumeProjects"]
    )
    skills = "".join(f'<p><strong>{e(item["label"])}.</strong> {e(item["items"])}</p>' for item in DATA["skills"][:2])
    degrees = "".join(
        f'<p><strong>{e(item["degree"])}</strong>, {e(item["institution"])}. {e(item["date"])}. {e(item["detail"])}</p>'
        for item in DATA["education"]
    )
    return f'''{head(route, f'{PROFILE["name"]} | Technical Product Resume', PROFILE["summary"], "resume.css")}
<body>
  <a class="skip-link web-only" href="#home">Skip to resume</a>
  <nav class="site-nav web-only" aria-label="Resume navigation">
    <div class="nav-inner">
      <a href="../../index.html">Portfolio</a><a href="#experience">Experience</a>
      <a href="#projects">Projects</a><a href="#skills">Skills</a>
      <a class="download" href="{Path(RESUME).name}.pdf" download>Download PDF</a>
    </div>
  </nav>
  <main id="home" class="resume">
    <header class="resume-header"><h1>{e(PROFILE["name"])}</h1>
      <p class="role">{e(PROFILE["title"])}</p>
      <ul class="contact" aria-label="Contact and profiles">{contact}</ul>
      <p class="summary">{e(PROFILE["summary"])}</p>
    </header>
    <section aria-labelledby="experience"><h2 id="experience">Professional Experience</h2>{''.join(roles)}</section>
    <section aria-labelledby="projects"><h2 id="projects">Selected Projects</h2>{projects}</section>
    <section class="skills" aria-labelledby="skills"><h2 id="skills">Product &amp; Technical Skills</h2>{skills}</section>
    <section class="education" aria-labelledby="education"><h2 id="education">Education</h2>{degrees}</section>
  </main>
</body>
</html>
'''


def redirect():
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex">
  <link rel="canonical" href="{e(BASE + RESUME + '.html')}">
  <meta http-equiv="refresh" content="0; url={Path(RESUME).name}.html">
  <title>Resume moved | {e(PROFILE["name"])}</title>
</head>
<body><p><a href="{Path(RESUME).name}.html">View the current Technical Product resume</a></p></body>
</html>
'''


def social():
    return f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><title>{e(PROFILE["name"])} social preview</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#101715;color:#f3f5f1;font:24px/1.3 "Segoe UI",sans-serif}}
main{{width:1200px;height:630px;padding:68px;display:grid;grid-template-columns:1fr 345px;gap:50px;align-items:center;border-top:8px solid #b8dfc0}}
h1{{font-size:76px;line-height:1.02;letter-spacing:-.055em;margin:12px 0 23px}}
small{{color:#b8dfc0;font-weight:650;letter-spacing:.045em}}p{{color:#c6d1cb;margin:0}}
img{{display:block;width:345px;height:345px;object-fit:cover;border-radius:12px}}
</style>
<main><div><small>{e(PROFILE["name"])}</small><h1>{e(PROFILE["role"])}</h1><p>Enterprise software · C#/.NET · Java/Spring Boot</p></div>
<img src="../{e(PROFILE["photo"])}" alt=""></main></html>
'''


def outputs():
    yield "index.html", home()
    yield "about.html", about()
    for project in CASE_STUDIES:
        yield project["route"], case_page(project)
    yield RESUME + ".html", resume()
    for name in ("dotnet-backend", "java-spring-boot-backend"):
        yield f"assets/resumes/alireza-nobakht-{name}-resume.html", redirect()
    yield "_tools/social-preview.html", social()
    urls = "".join(f"  <url><loc>{e(urljoin(BASE, page))}</loc></url>\n" for page in PAGES)
    yield "sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n"
    yield "robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n"
    missing = '''<div class="shell interior"><header class="interior-header">
    <h1>Page not found</h1><p>The portfolio or resume may have moved.</p>
    <div class="actions"><a class="button primary" href="/assets/resumes/alireza-nobakht-technical-product-resume.html">View current resume</a>
    <a class="button secondary" href="/">Go to homepage</a></div></header></div>'''
    page = site_page("404.html", "Page not found | Alireza Nobakht", "Find the current portfolio or resume.", missing)
    page = page.replace("<meta charset", '<meta name="robots" content="noindex">\n  <meta charset', 1)
    for relative in ("css/", "assets/", "about.html", "index.html"):
        page = page.replace(f'href="{relative}', f'href="/{relative}')
    yield "404.html", page


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if generated files are stale.")
    args = parser.parse_args()
    stale = []
    for route, content in outputs():
        path = ROOT / route
        content = "\n".join(line.rstrip() for line in content.splitlines()).rstrip() + "\n"
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                stale.append(route)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
    if stale:
        parser.exit(1, "Stale generated files: " + ", ".join(stale) + "\n")


if __name__ == "__main__":
    main()
