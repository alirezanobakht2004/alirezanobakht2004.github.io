"""Editorial page layouts, rendered from the shared portfolio record."""
from site_shared import DATA, PROFILE, RESUME, dates, e, prefix, site_page

CASES = [project for project in DATA["projects"] if "route" in project]


def intro(title, copy, label=""):
    label_markup = f'<p class="eyebrow">{e(label)}</p>' if label else ""
    return f'<header class="interior-header">{label_markup}<h1>{e(title)}</h1><p class="hero-lede">{e(copy)}</p></header>'


def crumb(route, section, parent=None):
    p = prefix(route)
    trail = f'<a href="{p}{parent[0]}">{e(parent[1])}</a>' if parent else ""
    return f'<nav class="breadcrumb" aria-label="Breadcrumb"><a href="{p}index.html">Home</a>{trail}<span aria-current="page">{e(section)}</span></nav>'


def flow(rows, caption):
    nodes = "".join(f'<li><strong>{e(title)}</strong><span>{e(detail)}</span></li>' for title, detail in rows)
    return f'<figure class="artifact flow-art"><ol class="flow">{nodes}</ol><figcaption>{e(caption)}</figcaption></figure>'


def matrix(headers, rows, caption):
    headings = "".join(f'<th scope="col">{e(heading)}</th>' for heading in headers)
    body = "".join(f'<tr><th scope="row">{e(row[0])}</th>' + "".join(
        f"<td>{e(cell)}</td>" for cell in row[1:]
    ) + "</tr>" for row in rows)
    return f'<figure class="artifact"><table><thead><tr>{headings}</tr></thead><tbody>{body}</tbody></table><figcaption>{e(caption)}</figcaption></figure>'


def links(route):
    p = prefix(route)
    return f'''<div class="actions">
      <a class="button primary" href="{p}{RESUME}.pdf" download>Download resume</a>
      <a class="button secondary" href="{p}{RESUME}.html">View resume</a>
    </div>'''


def case_list(projects, route=""):
    path = prefix(route)
    def detail(project):
        if not route:
            return ""
        return f'<p class="project-detail">{e(project["role"])} · {e(project["stack"])}</p>'

    return "".join(f'''<article class="case-row">
      <p class="eyebrow">{e(p["type"])} <span>{e(p["category"])}</span></p>
      <div><h3><a href="{path}{e(p["route"])}">{e(p["title"])} <span aria-hidden="true">↗</span></a></h3>
      <p>{e(p["lede"])}</p>{detail(p)}</div>
      <p class="case-proof">{e(p["proof"])}</p>
    </article>''' for p in projects)


def education():
    degrees = "".join(
        f'<li><strong>{e(x["degree"])}</strong><span>{e(x["institution"])} · {e(x["date"])}</span><span>{e(x["detail"])}</span></li>'
        for x in DATA["education"]
    )
    research = DATA["research"]
    publications = "".join(
        f'<li><strong><a href="{e(p["url"])}">{e(p["title"])}</a></strong><span>{e(p["authors"])} · {e(p["venue"])}</span><span>{e(p["detail"])}</span></li>'
        for p in DATA["publications"]
    )
    return f'''<div class="education-grid">
      <div><h3>Education</h3><ul class="records">{degrees}</ul></div>
      <div><h3>Research and publication</h3><ul class="records">
      <li><strong><a href="{e(research["url"])}">{e(research["title"])}</a></strong>
      <span>{e(research["kind"])}</span><span>{e(research["detail"])}</span></li>{publications}</ul></div>
    </div>'''


def home():
    route = ""
    dimensions = (
        ("Product management", "Define user-facing behavior, acceptance criteria and the evidence needed for the next release.", "competencies.html#requirements"),
        ("Business and systems", "Work with operational rules and dependencies across engineering and commercial ERP workflows.", "experience.html#top-tec"),
        ("Software engineering", "Assess feasibility using .NET API and Java field software experience, including access, validation and offline behavior.", "#skills"),
    )
    dimensions_markup = "".join(
        f'<article><h3>{e(title)}</h3><p>{e(copy)}</p><a href="{e(target)}" aria-label="Explore {e(title)}">Explore <span aria-hidden="true">↗</span></a></article>'
        for title, copy, target in dimensions
    )
    hiro, *other = CASES
    proof = "".join(f'<div><dt>{e(key)}</dt><dd>{e(value)}</dd></div>' for key, value in PROFILE["proof"])
    skills = "".join(
        f'<article><h3>{e(s["label"])}</h3><p>{e(s["items"])}</p><a href="{e(s["route"])}">{e(s["note"])}</a></article>'
        for s in DATA["skills"]
    )
    role = DATA["experience"][0]
    return site_page(route, f'{PROFILE["name"]} | Technical Product Management', PROFILE["intake"], f'''
<section class="shell hero" id="home" aria-labelledby="hero-title">
  <div>
    <p class="eyebrow">{e(PROFILE["name"])} <span>Technical Product Management</span></p>
    <h1 id="hero-title">{e(PROFILE["tagline"])}</h1>
    <p class="hero-lede">{e(PROFILE["intake"])}</p>
    <div class="actions">
      <a class="button primary" href="{RESUME}.pdf" download>Download resume</a>
      <a class="button secondary" href="experience.html#product-contributions">Explore product experience</a>
      <a class="plain-link" href="{e(PROFILE["linkedin"])}">LinkedIn</a>
    </div>
  </div>
  <figure class="portrait"><img src="{e(PROFILE["photo"])}" width="1200" height="1200" alt="Portrait of {e(PROFILE["name"])}" fetchpriority="high"><figcaption>{e(PROFILE["location"])}</figcaption></figure>
</section>
<dl class="shell facts" aria-label="Professional background">{proof}</dl>
<section class="shell section dimensions-section" aria-labelledby="dimensions-title">
  <div class="section-head"><h2 id="dimensions-title">What I bring to product work</h2><a href="competencies.html">Explore all 11 competencies</a></div>
  <div class="dimensions">{dimensions_markup}</div>
</section>
<section class="shell section" id="projects" aria-labelledby="work-title">
  <div class="section-head"><h2 id="work-title">Selected work</h2><a href="work/index.html">All work</a></div>
  <article class="feature">
    <div><p class="eyebrow">{e(hiro["type"])} <span>{e(hiro["category"])}</span></p>
    <h3>{e(hiro["title"])}</h3><p>{e(hiro["lede"])} {e(hiro["proof"])}</p>
    <a class="plain-link" href="{e(hiro["route"])}">Read the Hiro case study</a></div>
    {flow(hiro["diagram"], "Conceptual workflow based on the delivered platform.")}
  </article>
  {case_list(other)}
</section>
<section class="shell section" id="experience" aria-labelledby="experience-title">
  <div class="section-head"><h2 id="experience-title">Professional experience</h2><a href="experience.html">Full experience</a></div>
  <div class="experience-lead"><div><p class="eyebrow">{e(dates(role))}</p><h3>{e(role["short"])}</h3><p>{e(role["title"])}</p></div><p>{e(role["web"])}</p></div>
  <div class="experience-lead secondary-role"><div><p class="eyebrow">{e(dates(DATA["experience"][1]))}</p><h3>{e(DATA["experience"][1]["short"])}</h3></div><p>{e(DATA["experience"][1]["web"])}</p></div>
</section>
<section class="shell section lab-callout" id="product" aria-labelledby="lab-title">
  <div><p class="eyebrow">Product evidence library</p><h2 id="lab-title">Product Lab</h2>
    <p>Independent conceptual drafts for review, including an end-to-end ERP proposal.</p>
    <a href="approach.html">See my product management approach</a></div>
  <ul>{''.join(f'<li><a href="{e(lab["route"])}">{e(lab["title"])}</a></li>' for lab in DATA["labs"])}</ul>
</section>
<section class="shell section" id="skills" aria-labelledby="skills-title">
  <div class="section-head"><h2 id="skills-title">Product and engineering foundation</h2></div>
  <div class="skills-grid">{skills}</div>
</section>
<section class="shell section academics" id="education" aria-label="Education and research">{education()}</section>
<section class="shell section contact" id="resume" aria-labelledby="contact-title">
  <div id="contact"><h2 id="contact-title">Contact</h2><p>Open to technical product roles in enterprise software and API-driven platforms.</p><a href="mailto:{e(PROFILE["email"])}">{e(PROFILE["email"])}</a></div>
  {links(route)}
</section>''')


def work():
    from product import PRODUCT

    route = "work/index.html"
    hiro = CASES[0]
    supporting = []
    for project in DATA["projects"]:
        if "route" in project:
            continue
        label = e(project["title"])
        if item := next((entry for entry in PRODUCT["engineering"] if entry["id"] == project["id"]), None):
            label = f'<a href="../{e(item["route"])}">{label}</a>'
        elif "url" in project:
            label = f'<a href="{e(project["url"])}">{label}</a>'
        supporting.append(f'<li><strong>{label}</strong><span>{e(project["category"])}</span><span>{e(project["lede"])}</span></li>')
    groups = "".join(f'<section class="section"><h2>{label}</h2>{case_list(items, route)}</section>' for label, items in [
        ("More professional work", CASES[1:2]), ("Independent and portfolio projects", CASES[2:])
    ])
    return site_page(route, f'Work | {PROFILE["name"]}', "Technical product case studies and selected software engineering work.", f'''
<div class="shell interior">{crumb(route, "Work")}
{intro("Selected work", "Enterprise operations, field software, procurement and reservations. Each case study traces the workflow, the engineering decisions and what the work delivered.")}
<aside class="note"><strong>Current ERP work at Top Tec</strong><p>Read the public scope of my EPC ERP contribution.</p><a href="../experience.html#top-tec">View Top Tec experience</a></aside>
<section class="section" aria-labelledby="flagship-title">
<div class="feature"><div><p class="eyebrow">{e(hiro["type"])} <span>{e(hiro["category"])}</span></p>
<h2 id="flagship-title">{e(hiro["title"])}</h2><p>{e(hiro["lede"])}</p>
<p>{e(hiro["role"])} · {e(hiro["stack"])}</p>
<a class="plain-link" href="../{e(hiro["route"])}">Read the Hiro case study</a></div>
{flow(hiro["diagram"], "Conceptual workflow based on the delivered platform.")}</div></section>
{groups}
<section class="section"><h2>Engineering and research</h2><ul class="records">{''.join(supporting)}</ul>
<a href="tinyml.html">Read the TinyML case study</a> · <a href="../about.html#research">View academic work</a></section></div>''')


def experience():
    from product import functional_experience

    route = "experience.html"
    entries = []
    for role in DATA["experience"]:
        details = "".join(f'<div><h3>{e(k)}</h3><p>{e(v)}</p></div>' for k,v in role["details"])
        project_link = ('<p><a href="hiro-operations-management-platform.html">Hiro case study</a> · '
                        '<a href="work/offline-survey.html">Offline Survey case study</a></p>') if role.get("case") else ""
        details_markup = f'<div class="skills-grid">{details}</div>' if details else ""
        entries.append(f'''<article class="section role-section" id="{e(role["id"])}">
  <p class="eyebrow">{e(dates(role))}</p><h2>{e(role["short"])}</h2><p class="role-name">{e(role["title"])}</p>
  <p>{e(role["web"])}</p>{details_markup}{project_link}</article>''')
    return site_page(route, f'Experience | {PROFILE["name"]}', "Professional experience at Top Tec, Hiromap, and Ghalamchi.", f'''
<div class="shell interior">{crumb(route, "Experience")}
{intro("Professional experience", "From software for field and operations teams to ERP workflows that connect engineering and commercial work.")}
{functional_experience()}{''.join(entries)}{links(route)}</div>''')


def about():
    route = "about.html"
    story = "".join(f'<section class="section"><h2>{e(title)}</h2><p>{e(copy)}</p></section>' for title, copy in DATA["about"])
    return site_page(route, f'About | {PROFILE["name"]}', "Alireza Nobakht’s career direction, education and research.", f'''
<div class="shell interior">{crumb(route,"About")}{intro("About Alireza Nobakht", "I define workflow and API behavior across enterprise operations and connected products, with engineering experience in .NET and Java.")}
<div class="story readable">{story}</div>
<section class="section academics" id="research" aria-label="Education and research">{education()}</section>
{links(route)}</div>''')


def adjacent(entries, entry, route):
    p = prefix(route)
    i = entries.index(entry)
    neighbors = [(i-1,"Previous"), (i+1,"Next")]
    items = "".join(f'<a href="{p}{e(entries[j]["route"])}"><span>{label}</span>{e(entries[j]["title"])}</a>'
                    for j,label in neighbors if 0 <= j < len(entries))
    return f'<nav class="adjacent" aria-label="Related entries">{items}</nav>'


def case_page(project):
    route = project["route"]
    competency = {"hiro": "requirements", "field": "ux", "tender": "delivery", "travel": "technical"}[project["id"]]
    headings = [
        ("scope","Problem and users"), ("requirements","Requirements"), ("decision","Decision and trade-offs"),
        ("contribution","My contribution"), ("artifacts","Product artifacts"), ("architecture","Implementation"),
        ("outcome","Outcome and evidence"), ("reflection","Reflection"), ("measurement","What I’d measure next")
    ]
    names = dict(headings)
    toc = "".join(f'<li><a href="#{key}">{label}</a></li>' for key,label in headings)
    art = matrix(["Area", "User need", "Behavior"], project["artifact"], "Retrospective product artifact. The examples summarize workflow behavior at a conceptual level.")
    if "diagram" in project:
        diagram = flow(project["diagram"], "Conceptual workflow based on the delivered capability.")
    else:
        diagram = ""
    featured_diagram = diagram if project["id"] in {"hiro", "field"} else ""
    if not featured_diagram:
        art = diagram + art
    if example := project.get("acceptance"):
        art += f'<p class="note"><strong>Illustrative acceptance criterion.</strong> {e(example)}</p>'
    copy = {
        "scope": f'<p>{e(project["problem"])}</p><p><strong>Users.</strong> {e(project["users"])}</p>',
        "requirements": f'<p>{e(project["constraints"])}</p>',
        "decision": f'<p>{e(project["decision"])}</p><p><strong>Retrospective comparison.</strong> {e(project["alternative"])}</p>',
        "contribution": f'<p>{e(project["contribution"])}</p>',
        "artifacts": art,
        "architecture": f'<p>{e(project["solution"])}</p>',
        "outcome": f'<p>{e(project["outcome"])}</p>',
        "reflection": f'<p>{e(project["reflection"])}</p>',
        "measurement": f'<p>{e(project["measure"])}</p>',
    }
    detail = "".join(f'<section id="{key}"><h2>{names[key]}</h2>{copy[key]}</section>' for key,_ in headings)
    p = prefix(route)
    return site_page(route, f'{project["title"]} | {PROFILE["name"]}', project["lede"], f'''
<div class="shell interior">{crumb(route,"Case study",("work/index.html","Work"))}
{intro(project["title"],project["lede"],project["category"])}
<dl class="case-meta">
  <div><dt>Context</dt><dd>{e(project["type"])}</dd></div>
  <div><dt>My role</dt><dd>{e(project["role"])}</dd></div>
  <div><dt>Engineering</dt><dd>{e(project["stack"])}</dd></div>
</dl>
<div class="{'case-opening' if featured_diagram else 'case-outcome'}">
<aside class="note"><strong>What the work delivered</strong><p>{e(project["proof"])}</p></aside>{featured_diagram}</div>
<div class="interior-grid">
  <nav class="toc" aria-label="Case study contents"><h2>On this page</h2><ol>{toc}</ol></nav>
  <div class="story">{detail}</div>
</div>{adjacent(CASES,project,route)}<div class="actions"><a href="{p}competencies.html#{competency}">View related competency</a><a href="{p}work/index.html">All work</a></div></div>''')


def lab_index():
    from product import FLAGSHIP, LAB_DRAFT

    route = "lab/index.html"
    entries = "".join(f'''<article class="case-row">
      <p class="eyebrow">{e(LAB_DRAFT)}</p><div><h2><a href="../{e(lab["route"])}">{e(lab["title"])}</a></h2><p>{e(lab["lede"])}</p></div>
      <p class="case-proof">{e(lab["decision"])}</p></article>''' for lab in DATA["labs"] if lab["route"] != FLAGSHIP)
    return site_page(route, f'Product Lab | {PROFILE["name"]}', "Independent product exercises in ERP, release prioritization and APIs.", f'''
<div class="shell interior">{crumb(route,"Product Lab")}{intro("Product Evidence Lab", "Independent conceptual drafts prepared for review. The ERP and API scenarios are fictional.")}
<section class="feature" aria-labelledby="flagship-proposal"><div><p class="eyebrow">{e(LAB_DRAFT)}</p>
<h2 id="flagship-proposal">Contract changes without approval rework</h2><p>One ERP pilot, from the discovery plan to rollout gates and a KPI tree.</p>
<a class="plain-link" href="../{FLAGSHIP}">Open the ERP pilot proposal</a></div>
{flow([("Discover","Validate missing references and assignment delays"),("Define","Specify roles, states and acceptance behavior"),("Measure","Compare rework and cycle time against guardrails")],"Conceptual case sequence.")}</section>
<section aria-label="Companion drafts">{entries}</section></div>''')


def lab_page(lab):
    from product import LAB_DRAFT

    route = lab["route"]
    story = "".join(f'<section><h2>{e(title)}</h2><p>{e(copy)}</p></section>' for title,copy in lab["sections"])
    art = (flow(lab["diagram"], "Proposed workflow for a fictional product.") if "diagram" in lab else
           matrix(["Candidate","Expected impact and effort","Decision"],lab["matrix"],"Illustrative judgments for this exercise."))
    return site_page(route, f'{lab["title"]} | Product Lab', lab["lede"], f'''
<div class="shell interior">{crumb(route,"Exercise",("lab/index.html","Product Lab"))}
{intro(lab["title"],lab["lede"],LAB_DRAFT)}
<aside class="note"><strong>Decision</strong><p>{e(lab["decision"])}</p></aside>
{art}<div class="story readable">{story}</div>{adjacent(DATA["labs"],lab,route)}</div>''')
