"""Render the static portfolio and canonical HTML resume."""
from argparse import ArgumentParser
from pathlib import Path
from urllib.parse import urljoin

from editorial import about, case_page, experience, home, lab_index, lab_page, work
from engineering import ENGINEERING, expertise_page
from operations import BACKLOG_CSV, backlog_csv
from product import (AI_DRAFT, COMPETENCIES, FLAGSHIP, PLAYBOOK, PRODUCT, ai_page, approach_page,
                     competency_page, engineering_page, flagship, flagship_text)
from site_shared import BASE, CASE_STUDIES, DATA, PROFILE, PROJECTS, RESUME, ROOT, dates, e, head, site_page

PAGES = ("", "about.html", "experience.html", ENGINEERING, "work/index.html", "lab/index.html", COMPETENCIES, PLAYBOOK, AI_DRAFT,
         *(item["route"] for item in PRODUCT["engineering"]),
         *(project["route"] for project in CASE_STUDIES),
         *(lab["route"] for lab in DATA["labs"]), RESUME + ".html")


def skill_lines(groups):
    return ''.join(f'<p class="skill-line"><strong>{e(label)}.</strong> {e(copy)}</p>' for label, copy in groups)


def resume():
    route = RESUME + ".html"
    contact = f'''
      <li>{e(PROFILE["location"])}</li><li><a href="mailto:{e(PROFILE["email"])}">{e(PROFILE["email"])}</a></li>
      <li><a href="{e(PROFILE["linkedin"])}">LinkedIn</a></li>
      <li><a href="{e(PROFILE["github"])}">GitHub</a></li>
      <li><a href="{e(BASE)}">Portfolio</a></li>'''
    roles = []
    project_routes = {item["id"]: item["route"] for item in PRODUCT["engineering"]}
    project_routes.update({item["id"]: item["route"] for item in CASE_STUDIES + DATA["labs"]})
    for position, role in enumerate(DATA["experience"]):
        descriptions = [e(item) for item in role["resume"]]
        for phrase, case_id in role.get("resumeLinks", {}).items():
            label = e(phrase)
            index = next((i for i, description in enumerate(descriptions) if label in description), None)
            if index is None:
                raise ValueError(f'Resume link text "{phrase}" is missing from {role["id"]}.')
            case_url = e(urljoin(BASE, project_routes[case_id]))
            link = f'<a class="evidence-link" href="{case_url}">{label}</a>'
            descriptions[index] = descriptions[index].replace(label, link, 1)
        if position < 2:
            bullets = "".join(f"<li>{item}</li>" for item in descriptions)
            body = f'<p class="organization">{e(role["title"])}</p><ul>{bullets}</ul>'
        else:
            body = f'<p><span class="organization">{e(role["title"])}.</span> {" ".join(descriptions)}</p>'
        roles.append(f'''<article class="entry role-entry">
  <div class="entry-heading"><h3>{e(role["company"])}</h3><span class="date">{e(dates(role))}</span></div>
  {body}
</article>''')
    project_details = PROJECTS | {item["id"]: item for item in DATA["labs"]}
    projects = []
    for key in DATA["resumeProjects"]:
        item = project_details[key]
        title = e(item.get("resumeTitle", item["title"]))
        if case_route := project_routes.get(key):
            title = f'<a href="{e(urljoin(BASE, case_route))}">{title}</a>'
        kind = item.get("resumeType", item["type"])
        projects.append(f'''<article class="entry project">
  <h3>{title} <span class="project-type">· {e(kind)}</span></h3><p>{e(item["resume"])}</p>
</article>''')
    degrees = "".join(
        f'<p><strong>{e(item["degree"])}</strong>, {e(item["institution"])} · {e(item["date"])}'
        + (f' · {e(item["resumeDetail"])}' if "resumeDetail" in item else "") + "</p>"
        for item in DATA["education"]
    )
    research = DATA["research"]
    publications = " · ".join(
        f'<a href="{e(item["url"])}">{e(item.get("resumeTitle", item["title"]))} ({e(item["date"][:4])})</a>'
        for item in DATA["publications"]
    )
    return f'''{head(route, f'{PROFILE["name"]} | {PROFILE["role"]} Resume', PROFILE["summary"], "resume.css")}
<body>
  <a class="skip-link web-only" href="#home">Skip to resume</a>
  <nav class="site-nav web-only" aria-label="Resume navigation">
    <div class="nav-inner">
      <a href="/">Portfolio</a><a href="#experience">Experience</a>
      <a href="#projects">Projects</a><a href="#skills">Skills</a>
      <a href="{Path(RESUME).name}.txt">Plain text</a>
      <a class="download" href="{Path(RESUME).name}.pdf" download>Download PDF</a>
    </div>
  </nav>
  <main id="home" class="resume">
    <header class="resume-header">
      <div class="resume-identity">
        <h1>{e(PROFILE["name"])}</h1>
        <p class="role">{e(PROFILE["role"])}</p>
      </div>
      <ul class="contact" aria-label="Contact and profiles">{contact}</ul>
    </header>
    <section class="profile-summary" aria-label="Profile"><p>{e(PROFILE["summary"])}</p></section>
    <section aria-labelledby="experience"><h2 id="experience">Professional Experience</h2>{''.join(roles)}</section>
    <section aria-labelledby="projects"><h2 id="projects">Independent Projects</h2>{''.join(projects)}</section>
    <div class="resume-details">
      <section class="skills" aria-labelledby="skills"><h2 id="skills">Skills</h2>{skill_lines(DATA["resumeCompetencies"])}</section>
      <section class="education" aria-labelledby="education"><h2 id="education">Education &amp; Research</h2>{degrees}
        <p><strong>Research.</strong> <a href="{e(research["url"])}">TinyML edge-cloud inference</a> · {publications}</p>
      </section>
    </div>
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
<body><p><a href="{Path(RESUME).name}.html">View the current resume</a></p></body>
</html>
'''


def social():
    return f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><title>{e(PROFILE["name"])} social preview</title>
<link rel="stylesheet" href="../css/type.css">
<style>
*{{box-sizing:border-box}}body{{margin:0;color:#fff8ec;font:23px/1.4 "Source Sans 3","Segoe UI",system-ui,sans-serif}}
main{{width:1200px;height:630px;padding:62px;display:grid;grid-template-columns:1fr 315px;gap:48px;align-items:center;background:linear-gradient(115deg,#112521 40%,#213b32);border-top:6px solid #efb882}}
h1{{font-family:"Source Serif 4",Georgia,serif;font-size:76px;font-weight:500;line-height:1.02;letter-spacing:-.055em;margin:14px 0 26px}}
small{{color:#efb882;font-size:23px;font-weight:600}}p{{color:#d1ddd5;margin:0}}
.specialization{{margin-top:24px;border-top:1px solid #53655c;padding-top:12px}}
img{{display:block;width:315px;height:363px;object-fit:cover;object-position:right 20%;border-top:3px solid #efb882}}
</style>
<main><div><small>{e(PROFILE["role"])}</small><h1>{e(PROFILE["name"])}</h1><p>{e(PROFILE["support"])}</p><p class="specialization">C#/.NET · Java/Spring Boot · React/Next.js</p></div>
<img src="../{e(PROFILE["photo"])}" alt=""></main></html>
'''


def outputs():
    yield "index.html", home()
    yield "about.html", about()
    yield "experience.html", experience()
    yield ENGINEERING, expertise_page()
    yield COMPETENCIES, competency_page()
    yield PLAYBOOK, approach_page()
    yield AI_DRAFT, ai_page()
    for item in PRODUCT["engineering"]:
        yield item["route"], engineering_page(item)
    yield "work/index.html", work()
    yield "lab/index.html", lab_index()
    for lab in DATA["labs"]:
        yield lab["route"], flagship() if lab["route"] == FLAGSHIP else lab_page(lab)
    yield "lab/erp-approval-brief.txt", flagship_text()
    yield BACKLOG_CSV, backlog_csv(PRODUCT["backlog"])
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
    for relative in ("css/", "assets/", "about.html", "experience.html", "engineering.html", "work/", "lab/", "competencies.html", "index.html"):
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
