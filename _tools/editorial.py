"""Editorial page layouts, rendered from the shared portfolio record."""
from site_shared import DATA, PROFILE, RESUME, dates, e, prefix, site_page

CASES = [project for project in DATA["projects"] if "route" in project]


def intro(title, copy, label=""):
    label_markup = f'<p class="eyebrow">{e(label)}</p>' if label else ""
    return f'<header class="interior-header">{label_markup}<h1>{e(title)}</h1><p class="hero-lede">{e(copy)}</p></header>'


def crumb(route, section, parent=None):
    p = prefix(route)
    trail = f'<a href="{p}{parent[0]}">{e(parent[1])}</a>' if parent else ""
    return f'<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a>{trail}<span aria-current="page">{e(section)}</span></nav>'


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


def case_list(projects, route):
    path = prefix(route)
    decisions = {item["id"]: item for item in DATA["selectedDecisions"]}
    rows = []
    for project in projects:
        item = decisions[project["id"]]
        rows.append(f'''<article class="case-row" id="evidence-{e(project["id"])}">
      <p class="eyebrow">{e(project["type"])} <span>{e(project["category"])}</span></p>
      <div><h3><a href="{path}{e(project["route"])}">{e(project["title"])}</a></h3>
      <p>{e(item["summary"])}</p><p class="project-detail">{e(project["stack"])}</p></div>
      <p class="case-proof"><a href="{path}{e(project["route"])}#decision">{e(item["title"])}</a></p>
    </article>''')
    return "".join(rows)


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
    from product import PRODUCT

    projects = {project["id"]: project for project in CASES + PRODUCT["engineering"]}
    cards = []
    for item in DATA["homeProjects"]:
        project = projects[item["id"]]
        cards.append(f'''<article class="evidence-item">
      <p class="eyebrow">{e(item["area"])}</p>
      <h3><a href="{e(project["route"])}">{e(project["title"])}</a></h3>
      <p>{e(item["summary"])}</p>
      <p class="project-detail">{e(project["stack"])}</p>
    </article>''')
    decisions = {item["id"]: item for item in DATA["selectedDecisions"]}
    featured = []
    for key in ("supplier-selection", "field", "hiro"):
        project, decision = projects[key], decisions[key]
        featured.append(f'''<article>
      <p class="case-company">{e(project["category"])}</p>
      <h3><a href="{e(project["route"])}">{e(decision["title"])}</a></h3>
      <p>{e(decision["summary"])}</p>
    </article>''')
    stack_links = "".join(
        f'<a href="engineering.html#{e(stack["id"])}">{e(stack["label"])}</a>'
        for stack in DATA["engineeringStacks"]
    )
    stories = "".join(f'''<article class="practice-story" id="{e(story["id"])}">
  <h3>{e(story["title"])}</h3>
  <div><p>{e(story["context"])}</p><p>{e(story["practice"])}</p>
    <a class="plain-link" href="{e(story["route"])}">{e(story["label"])} <span aria-hidden="true">→</span></a></div>
</article>''' for story in DATA["practiceStories"])
    return site_page("", f'{PROFILE["name"]} | {PROFILE["role"]}', PROFILE["summary"], f'''
<section class="hero" id="home" aria-labelledby="hero-title">
  <div class="shell hero-layout">
  <div class="hero-intro">
    <p class="hero-role">{e(PROFILE["role"])}</p>
    <h1 id="hero-title">{e(PROFILE["name"])}</h1>
    <p class="hero-lede">{e(PROFILE["summary"])}</p>
    <div class="actions">
      <a class="button primary" href="#product-decisions">Product case studies <span aria-hidden="true">↓</span></a>
      <a class="button secondary" href="engineering.html">Backend work <span aria-hidden="true">↗</span></a>
      <a class="hero-resume" href="{RESUME}.pdf" download>Download resume</a>
    </div>
    <nav class="stack-links" aria-label="Engineering stacks">{stack_links}</nav>
  </div>
  <figure class="hero-portrait">
    <img src="{e(PROFILE["photo"])}" width="1200" height="1200" fetchpriority="high" alt="Portrait of {e(PROFILE["name"])}">
    <figcaption>{e(PROFILE["location"])}</figcaption>
  </figure>
  </div>
</section>
<section class="shell decision-feature" id="product-decisions" aria-labelledby="decision-feature-title">
  <div class="section-head"><h2 id="decision-feature-title">Product decisions in practice</h2><a class="plain-link" href="work/index.html#decisions">All case studies <span aria-hidden="true">→</span></a></div>
  <div class="decision-feature-grid">{''.join(featured)}</div>
</section>
<section class="shell section home-practice" id="skills" aria-labelledby="practice-title">
  <div class="section-head"><h2 id="practice-title">How I work</h2><a class="plain-link" href="competencies.html">Skills and evidence <span aria-hidden="true">→</span></a></div>
  {stories}
</section>
<section class="shell section home-work" aria-labelledby="projects">
  <div class="section-head"><h2 id="projects">Selected work</h2><a class="plain-link" href="work/index.html#decisions">All case studies <span aria-hidden="true">→</span></a></div>
  <div class="evidence-grid">{''.join(cards)}</div>
  <a class="plain-link" id="experience" href="experience.html">See professional experience <span aria-hidden="true">→</span></a>
</section>
<section class="shell section lab-callout" id="product" aria-labelledby="lab-title">
  <div><h2 id="lab-title">Product Workbench</h2>
    <p>Independent examples of prioritization, design handoff and delivery planning.</p>
    <a class="plain-link" href="lab/index.html">Browse the workbench <span aria-hidden="true">→</span></a></div>
  <ul><li><a href="lab/design-handoff.html"><strong>Design Handoff Hub</strong><span>From a Figma state to a Jira story, an API contract and a QA scenario</span></a></li>
      <li id="operations"><a href="lab/erp-approval.html#backlog"><strong>Approval workflow backlog</strong><span>How a proposed release breaks down into sprint scope and acceptance criteria</span></a></li>
      <li id="product-analytics"><a href="approach.html#product-analytics"><strong>Measuring whether a release worked</strong><span>Example KPIs for onboarding, workflows and developer APIs</span></a></li></ul>
</section>
<section class="shell section contact" id="resume" aria-labelledby="contact-title">
  <div id="contact"><h2 id="contact-title">Contact</h2>
    <a href="mailto:{e(PROFILE["email"])}">{e(PROFILE["email"])}</a>
    <div class="actions"><a href="{e(PROFILE["github"])}">GitHub</a><a href="{e(PROFILE["linkedin"])}">LinkedIn</a>
      <a id="education" href="about.html#research">Education and research</a></div>
  </div>
  {links("")}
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
  <div class="section-head"><h2 id="work-decisions-title">Case studies</h2><a href="../experience.html#top-tec">Current work at Top Tec</a></div>
  {case_list(sorted(CASES, key=lambda project: project["type"] != "Professional work"), route)}
</section>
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
                        '<a href="work/geospatial.html">Java and React maps</a><a href="work/offline-survey.html">Offline Survey</a>'
                        '<a href="work/connected-systems.html">Connected systems</a></div>') if role["id"] == "hiromap" else ""
        details_markup = f'<div class="skills-grid">{details}</div>' if details else ""
        if role["id"] == "top-tec":
            project_link = f'''<div class="actions"><a href="work/supplier-selection.html">Supplier selection case study</a></div>
<nav class="actions related-competencies" aria-label="Requirements and business competencies">{competency_links(("requirements", "business"), route)}</nav>'''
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
    return site_page(route, f'About | {PROFILE["name"]}', "Alireza Nobakht’s path from backend development to technical product work, education and research.", f'''
<div class="shell interior">{crumb(route,"About")}{intro("About Alireza Nobakht", "My backend work grew to include the decisions behind the software, from workflow requirements to acceptance and release.")}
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
    result_label = project.get("proofLabel", "Delivered" if project["type"] == "Professional work" else "Built")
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
<dl class="case-brief">
  <div><dt>Decision</dt><dd>{e(project["decision"])}</dd></div>
  <div><dt>My contribution</dt><dd>{e(project["contribution"])}</dd></div>
  <div><dt>{result_label}</dt><dd>{e(project["proof"])}</dd></div>
</dl>
{featured_diagram}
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
