"""Render the static portfolio and canonical HTML resume."""
from argparse import ArgumentParser
from pathlib import Path
from urllib.parse import urljoin

from editorial import about, case_page, experience, home, lab_index, lab_page, work
from engineering import ENGINEERING, expertise_page
from product import (AI_DRAFT, COMPETENCIES, FLAGSHIP, PLAYBOOK, PRODUCT, ai_page, approach_page,
                     competency_page, engineering_page, flagship, flagship_text)
from site_shared import BASE, CASE_STUDIES, DATA, PROFILE, PROJECTS, RESUME, ROOT, dates, e, head, site_page

PAGES = ("", "about.html", "experience.html", ENGINEERING, "work/index.html", "lab/index.html", COMPETENCIES, PLAYBOOK, AI_DRAFT,
         *(item["route"] for item in PRODUCT["engineering"]),
         *(project["route"] for project in CASE_STUDIES),
         *(lab["route"] for lab in DATA["labs"]), RESUME + ".html")


def skill_lines(groups):
    return ''.join(f'<p><strong>{e(label)}.</strong> {e(copy)}</p>' for label, copy in groups)


def resume():
    route = RESUME + ".html"
    contact = f'''
      <li>{e(PROFILE["location"])}</li><li><a href="mailto:{e(PROFILE["email"])}">{e(PROFILE["email"])}</a></li>
      <li><a href="{e(PROFILE["linkedin"])}">LinkedIn</a></li>
      <li><a href="{e(PROFILE["github"])}">GitHub</a></li>
      <li><a href="{e(BASE)}">Portfolio</a></li>'''
    roles = []
    for role in DATA["experience"]:
        descriptions = [e(item) for item in role["resume"]]
        if case_id := role.get("case"):
            project = PROJECTS[case_id]
            case_url = e(urljoin(BASE, project["route"]))
            label = e(role["caseLabel"])
            descriptions[0] = descriptions[0].replace(label, f'<a href="{case_url}">{label}</a>', 1)
        page_break = ' resume-page-two' if role["id"] == "ghalamchi" else ''
        roles.append(f'''<article class="entry{page_break}">
  <div class="entry-heading"><h3>{e(role["title"])}</h3><span class="date">{e(dates(role))}</span></div>
  <p class="organization">{e(role["company"])}</p><ul>{''.join(f'<li>{item}</li>' for item in descriptions)}</ul>
</article>''')
    project_routes = {item["id"]: item["route"] for item in PRODUCT["engineering"]}
    project_routes.update({item["id"]: item["route"] for item in CASE_STUDIES})
    projects = "".join(
        f'<article class="entry project"><h3><a href="{e(urljoin(BASE, project_routes[key]))}">{e(PROJECTS[key]["title"])}</a></h3>'
        f'<p>{e(PROJECTS[key]["resume"])}</p></article>'
        for key in DATA["resumeProjects"]
    )
    competencies = DATA["resumeCompetencies"]
    degrees = "".join(
        f'<p><strong>{e(item["degree"])}</strong>, {e(item["institution"])}. {e(item["date"])}. {e(item["detail"])}</p>'
        for item in DATA["education"]
    )
    research = DATA["research"]
    publications = "".join(
        f'<p>{e(item["authors"])}. <a href="{e(item["url"])}">{e(item["title"])}</a> {e(item["venue"])}, {e(item["date"][:4])}.</p>'
        for item in DATA["publications"]
    )
    return f'''{head(route, f'{PROFILE["name"]} | {PROFILE["role"]} Resume', PROFILE["summary"], "resume.css")}
<body>
  <a class="skip-link web-only" href="#home">Skip to resume</a>
  <nav class="site-nav web-only" aria-label="Resume navigation">
    <div class="nav-inner">
      <a href="../../index.html">Portfolio</a><a href="#experience">Experience</a>
      <a href="#projects">Projects</a><a href="#skills">Skills</a>
      <a href="{Path(RESUME).name}.txt">Plain text</a>
      <a class="download" href="{Path(RESUME).name}.pdf" download>Download PDF</a>
    </div>
  </nav>
  <main id="home" class="resume">
    <header class="resume-header"><h1>{e(PROFILE["name"])}</h1>
      <p class="role">{e(PROFILE["role"])}</p>
      <ul class="contact" aria-label="Contact and profiles">{contact}</ul>
      <p class="summary">{e(PROFILE["summary"])}</p>
    </header>
    <section class="skills" aria-labelledby="competencies"><h2 id="competencies">Core Product &amp; Business Competencies</h2>{skill_lines(competencies["product"] + competencies["business"])}</section>
    <section class="skills" aria-labelledby="skills"><h2 id="skills">Core Software Engineering Expertise</h2>{skill_lines(competencies["engineering"])}</section>
    <section aria-labelledby="experience"><h2 id="experience">Professional Experience</h2>{''.join(roles)}</section>
    <section aria-labelledby="projects"><h2 id="projects">Selected Product &amp; Engineering Projects</h2>{projects}</section>
    <section class="skills" aria-labelledby="additional-skills"><h2 id="additional-skills">Additional Technical Expertise</h2>{skill_lines(competencies["additional"])}</section>
    <section class="education" aria-labelledby="education"><h2 id="education">Education</h2>{degrees}</section>
    <section class="education" aria-labelledby="research"><h2 id="research">Research and Publication</h2>
      <p><strong><a href="{e(research["url"])}">{e(research["title"])}</a></strong>. {e(research["resume"])}</p>{publications}</section>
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
    product_role, engineering_role = PROFILE["role"].split(" | ")
    return f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><title>{e(PROFILE["name"])} social preview</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#152236;color:#fbf8f1;font:24px/1.3 "Segoe UI",sans-serif}}
main{{width:1200px;height:630px;padding:68px;display:grid;grid-template-columns:1fr 345px;gap:50px;align-items:center;border-top:8px solid #ffd0a1}}
h1{{font-family:Georgia,serif;font-size:65px;line-height:1.02;letter-spacing:-.055em;margin:12px 0 23px}}
h1 span{{display:block;color:#ffd0a1;font-size:.85em;margin-top:.2em}}
small{{color:#ffd0a1;font-weight:650;letter-spacing:.045em}}p{{color:#d8e0ed;margin:0}}
img{{display:block;width:345px;height:410px;object-fit:cover;object-position:63% 20%;border-top:2px solid #ffd0a1}}
</style>
<main><div><small>{e(PROFILE["name"])}</small><h1>{e(product_role)}<span>&amp; {e(engineering_role)}</span></h1><p>{e(PROFILE["support"])}</p></div>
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
