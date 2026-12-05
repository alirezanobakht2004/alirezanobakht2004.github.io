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
    headings = "".join(f'<th role="columnheader" scope="col">{e(heading)}</th>' for heading in headers)
    body = "".join(f'<tr role="row"><th role="rowheader" scope="row">{e(row[0])}</th>' + "".join(
        f'<td role="cell"><span class="matrix-label" aria-hidden="true">{e(label)}</span>{e(cell)}</td>'
        for label, cell in zip(headers[1:], row[1:], strict=True)
    ) + "</tr>" for row in rows)
    return f'<figure class="artifact"><table role="table"><thead role="rowgroup"><tr role="row">{headings}</tr></thead><tbody role="rowgroup">{body}</tbody></table><figcaption>{e(caption)}</figcaption></figure>'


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


def selected_decisions(route):
    p = prefix(route)
    projects = {item["id"]: item for item in CASES}
    return "".join(f'''<article class="evidence-item" id="evidence-{e(item["id"])}">
  <p class="eyebrow">{e(item["lens"])} <span>{e(projects[item["id"]]["type"])}</span></p>
  <h3>{e(item["title"])}</h3><p>{e(item["summary"])}</p>
  <a href="{p}{e(projects[item["id"]]["route"])}#decision">Read the {e(projects[item["id"]]["title"])} decision</a>
</article>''' for item in DATA["selectedDecisions"])


def home():
    from operations import agile_preview
    from product import PRODUCT

    route = ""
    value = "".join(f'<li><strong>{e(title)}</strong><span>{e(copy)}</span></li>' for title, copy in DATA["value"])
    dimensions = "".join(
        f'<article><h3>{e(title)}</h3><p>{e(copy)}</p><a href="{e(url)}">{e(label)}</a></article>'
        for title, copy, url, label in DATA["professionalDimensions"]
    )
    proof = "".join(f'<div><dt>{e(key)}</dt><dd>{e(value)}</dd></div>' for key, value in PROFILE["proof"])
    foundation = "".join(
        f'<article><h3>{e(s["label"])}</h3><p>{e(s["items"])}</p><a href="{e(s["route"])}">{e(s["note"])}</a></article>'
        for s in DATA["skills"][1:3]
    )
    experience_preview = "".join(f'''<div class="experience-lead">
  <div><p class="eyebrow">{e(dates(role))}</p><h3><a href="experience.html#{e(role["id"])}">{e(role["short"])}</a></h3>
  <p>{e(role["title"])}</p></div><p>{e(role["web"])}</p></div>''' for role in DATA["experience"][:2])
    engineering = {item["id"]: item for item in PRODUCT["engineering"]}
    handoff = next(item for item in DATA["labs"] if item["id"] == "design-handoff")
    projects = "".join(f'''<article><h3><a href="{e(item["route"])}">{e(item["title"])}</a></h3><p>{e(item["lede"])}</p></article>'''
                       for item in (handoff, engineering["ledger"], engineering["geo"]))
    return site_page(route, f'{PROFILE["name"]} | {PROFILE["role"]}', PROFILE["intake"], f'''
<section class="shell hero" id="home" aria-labelledby="hero-title">
  <div>
    <p class="eyebrow">{e(PROFILE["name"])}</p>
    <h1 id="hero-title">{e(PROFILE["role"])}</h1>
    <p class="hero-focus">{e(PROFILE["support"])}</p>
    <p class="hero-lede">{e(PROFILE["intake"])}</p>
    <div class="actions"><a class="button primary" href="{RESUME}.pdf" download>Download resume</a></div>
    <div class="hero-links"><a href="approach.html#jira">Jira and Scrum</a><a href="engineering.html#stacks">.NET and Java</a><a href="#product-decisions">Selected decisions</a><a href="#contact">Contact</a></div>
  </div>
  <div class="hero-practice">
    <h2>From discovery to delivery</h2>
    <ul>{value}</ul>
  </div>
</section>
<dl class="shell facts" aria-label="Professional background">{proof}</dl>
<section class="shell section" aria-labelledby="dimensions-title">
  <div class="section-head"><h2 id="dimensions-title">Core expertise</h2><a href="competencies.html">All 20 competency domains</a></div>
  <div class="professional-dimensions">{dimensions}</div>
</section>
{agile_preview()}
<section class="shell section" id="experience" aria-labelledby="experience-title">
  <div class="section-head"><h2 id="experience-title">Professional experience</h2><a href="experience.html">Full experience</a></div>
  {experience_preview}
</section>
<section class="shell section" id="product-decisions" aria-labelledby="decisions-title">
  <div class="section-head"><h2 id="decisions-title">Selected product decisions</h2><a href="work/index.html#decisions">Browse all cases</a></div>
  <div class="evidence-grid">{selected_decisions(route)}</div>
</section>
<section class="shell section" id="product-analytics" aria-labelledby="analytics-title">
  <div class="section-head"><h2 id="analytics-title">Product strategy and analytics</h2><a href="approach.html#product-analytics">Compare measurement approaches</a></div>
  <div class="professional-dimensions">
    <article><h3>Choose an outcome</h3><p>Define what should change for the user. Prioritize the smallest release that can test whether the change matters.</p><a href="approach.html#priorities-framework-title">Prioritization and scope</a></article>
    <article><h3>Define success</h3><p>Set a baseline and a KPI, agree on an OKR, and choose guardrails for quality, reliability and customer experience.</p><a href="approach.html#product-analytics">KPIs, OKRs and guardrails</a></article>
    <article><h3>Decide what changes next</h3><p>Compare activation, adoption or workflow outcomes across comparable groups before expanding the release.</p><a href="approach.html#improvement">Feedback and roadmap changes</a></article>
  </div>
</section>
<section class="shell section" id="skills" aria-labelledby="skills-title">
  <div class="section-head"><h2 id="skills-title">Hands-on software engineering</h2><a href="engineering.html#stacks">Engineering expertise</a></div>
  <div class="engineering-grid">{foundation}</div>
</section>
<section class="shell section" id="projects" aria-labelledby="work-title">
  <div class="section-head"><h2 id="work-title">Selected projects</h2><a href="work/index.html">All work</a></div>
  <div class="professional-dimensions">{projects}</div>
</section>
<section class="shell section lab-callout" id="product" aria-labelledby="lab-title">
  <div><h2 id="lab-title">Product Workbench</h2>
    <p>Independent examples of requirements, design handoff, delivery and measurement.</p>
    <div class="actions"><a href="lab/index.html">Browse product artifacts</a></div></div>
  <ul><li><a href="lab/design-handoff.html">Design Handoff Hub concept</a></li>
      <li><a href="lab/erp-approval.html#backlog">Sample Jira-ready backlog</a></li></ul>
</section>
<section class="shell section academics" id="education" aria-label="Education and research">{education()}</section>
<section class="shell section contact" id="resume" aria-labelledby="contact-title">
  <div id="contact"><h2 id="contact-title">Contact</h2><p>{e(PROFILE["availability"])}</p><a href="mailto:{e(PROFILE["email"])}">{e(PROFILE["email"])}</a>
  <div class="actions"><a href="{e(PROFILE["github"])}">GitHub</a><a href="{e(PROFILE["linkedin"])}">LinkedIn</a></div></div>
  {links(route)}
</section>''')


def work():
    from operations import decisions_markup
    from product import PRODUCT

    route = "work/index.html"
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
    return site_page(route, f'Work | {PROFILE["name"]}', "Technical product case studies and selected software engineering work.", f'''
<div class="shell interior">{crumb(route, "Work")}
{intro("Selected work", "Examples of defining product behavior, scoping features and building reliable software. The cases identify the constraints, my contribution and the delivered behavior.")}
<section class="section" id="decisions" aria-labelledby="work-decisions-title">
  <div class="section-head"><h2 id="work-decisions-title">Selected product decisions</h2></div>
  <div class="evidence-grid">{selected_decisions(route)}</div>
</section>
<section class="section"><h2>Full case studies</h2>{case_list(CASES, route)}</section>
<section class="section"><h2>Engineering and research</h2><ul class="records">{''.join(supporting)}</ul>
<a href="tinyml.html">Read the TinyML case study</a> · <a href="../about.html#research">View academic work</a></section>
<section class="section"><h2>Independent and illustrative decisions</h2>
<div class="decision-records">{decisions_markup(PRODUCT["decisions"])}</div></section></div>''')


def experience():
    from product import competency_links, functional_experience

    route = "experience.html"
    entries = []
    for role in DATA["experience"]:
        details = "".join(f'<div><h3>{e(k)}</h3><p>{e(v)}</p></div>' for k,v in role["details"])
        project_link = ('<div class="actions"><a href="hiro-operations-management-platform.html">Hiro operations</a>'
                        '<a href="work/offline-survey.html">Offline Survey</a><a href="work/geospatial.html">Geospatial data</a>'
                        '<a href="work/connected-systems.html">Connected systems</a></div>') if role.get("case") else ""
        details_markup = f'<div class="skills-grid">{details}</div>' if details else ""
        if role["id"] == "top-tec":
            project_link = f'<nav class="actions related-competencies" aria-label="Requirements and business competencies">{competency_links(("requirements", "business"), route)}</nav>'
        entries.append(f'''<article class="section role-section" id="{e(role["id"])}">
  <p class="eyebrow">{e(dates(role))}</p><h2>{e(role["short"])}</h2><p class="role-name">{e(role["title"])}</p>
  <p>{e(role["web"])}</p>{details_markup}{project_link}</article>''')
    return site_page(route, f'Experience | {PROFILE["name"]}', "Professional experience at Top Tec, Hiromap, and Ghalamchi.", f'''
<div class="shell interior">{crumb(route, "Experience")}
{intro("Professional experience", "Requirements, workflow design and hands-on delivery across my professional roles.")}
{''.join(entries)}{functional_experience()}
<p class="note"><strong>Agile working practices.</strong> I use Jira and Scrum to connect requirements, backlog refinement and delivery. <a href="approach.html#jira">See the operating model and sample backlog</a>.</p>
<div class="actions"><a href="lab/index.html">Product Workbench</a><a href="engineering.html">Engineering expertise</a></div>
{links(route)}</div>''')


def about():
    route = "about.html"
    story = "".join(f'<section class="section"><h2>{e(title)}</h2><p>{e(copy)}</p></section>' for title, copy in DATA["about"])
    return site_page(route, f'About | {PROFILE["name"]}', PROFILE["intake"], f'''
<div class="shell interior">{crumb(route,"About")}{intro(PROFILE["role"], "I’m Alireza Nobakht. I work across product strategy, requirements and hands-on software development in .NET and Java.")}
<div class="about-story"><div class="story readable">{story}</div>
<figure class="portrait about-portrait"><img src="{e(PROFILE["photo"])}" width="1200" height="1200" alt="Portrait of {e(PROFILE["name"])}"><figcaption>{e(PROFILE["location"])}</figcaption></figure></div>
<section class="section academics" id="research" aria-label="Education and research">{education()}</section>
<p class="readable">{e(PROFILE["availability"])}</p>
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
    from product import competency_links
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
    selected = {item["id"] for item in DATA["selectedDecisions"]}
    result_label = "Delivered" if project["type"] == "Professional work" else "Built"
    copy = {
        "scope": f'<p>{e(project["problem"])}</p><p><strong>Users.</strong> {e(project["users"])}</p>',
        "requirements": f'<p>{e(project["constraints"])}</p>',
        "decision": f'<p>{e(project["decision"])}</p><p><strong>Retrospective comparison.</strong> {e(project["alternative"])}</p>'
                    + (f'<p><strong>{result_label}.</strong> {e(project["proof"])}</p><p><strong>My contribution.</strong> {e(project["contribution"])}</p>'
                       if project["id"] in selected else ""),
        "contribution": f'<p>{e(project["contribution"])}</p>',
        "artifacts": art,
        "architecture": f'<p>{e(project["solution"])}</p>',
        "outcome": f'<p>{e(project["outcome"])}</p>',
        "reflection": f'<p>{e(project["implications"])}</p><p>{e(project["reflection"])}</p>',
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
</div>{adjacent(CASES,project,route)}
<nav class="actions related-competencies" aria-label="Related competencies">{competency_links(project["links"], route)}</nav>
<div class="actions"><a href="{p}work/index.html">All work</a></div></div>''')


def lab_index():
    from product import FLAGSHIP, LAB_DRAFT, workbench_collections

    route = "lab/index.html"
    entries = "".join(f'''<article class="case-row">
      <p class="eyebrow">{e(LAB_DRAFT)}</p><div><h2><a href="../{e(lab["route"])}">{e(lab["title"])}</a></h2><p>{e(lab["lede"])}</p></div>
      <p class="case-proof">{e(lab["decision"])}</p></article>''' for lab in DATA["labs"] if lab["route"] != FLAGSHIP)
    return site_page(route, f'Product Workbench | {PROFILE["name"]}', "Independent artifacts for product discovery, design handoff, API onboarding, Agile delivery and measurement.", f'''
<div class="shell interior">{crumb(route,"Product Workbench")}{intro("Product Workbench", "Independent exercises spanning design handoff, API onboarding, prioritization and delivery. Each example describes the proposed scope, assumptions and validation.")}
<p class="note"><a href="../work/index.html#decisions">See decisions from professional and built portfolio work</a>.</p>
<section class="section" aria-label="Independent examples"><h2>Independent examples</h2>{entries}</section>
<section class="section" aria-labelledby="pilot-artifacts-title"><h2 id="pilot-artifacts-title">End-to-end pilot artifacts</h2>
<p>Six artifacts share a fictional approval scenario. <a href="../{FLAGSHIP}">Open the complete pilot</a>.</p>
{workbench_collections()}</section>
<p><a href="ai-assist.html">Open the AI evaluation exercise</a></p></div>''')


def lab_page(lab):
    from product import LAB_DRAFT

    route = lab["route"]
    story = "".join(f'<section><h2>{e(title)}</h2><p>{e(copy)}</p></section>' for title,copy in lab["sections"])
    art = (flow(lab["diagram"], "Proposed workflow for a fictional product.") if "diagram" in lab else
           matrix(["Candidate","Expected impact and effort","Decision"],lab["matrix"],"Illustrative judgments for this exercise."))
    if "decisionRecord" in lab:
        record = lab["decisionRecord"]
        story += f'<section><h2>Architecture decision record</h2>{matrix(record["headers"], record["rows"], record["caption"])}</section>'
    return site_page(route, f'{lab["title"]} | Product Workbench', lab["lede"], f'''
<div class="shell interior">{crumb(route,"Exercise",("lab/index.html","Product Workbench"))}
{intro(lab["title"],lab["lede"],LAB_DRAFT)}
<aside class="note"><strong>Decision</strong><p>{e(lab["decision"])}</p></aside>
{art}<div class="story readable">{story}</div>{adjacent(DATA["labs"],lab,route)}</div>''')
