"""Evidence-linked product capability, playbook and case layouts."""
import json

from editorial import crumb, flow, intro, links, matrix
from site_shared import PROFILE, ROOT, e, prefix, site_page

PRODUCT = json.loads((ROOT / "_content/product.json").read_text(encoding="utf-8"))
FLAGSHIP = "lab/erp-approval.html"
COMPETENCIES = "competencies.html"
PLAYBOOK = "approach.html"
LAB_DRAFT = "Independent conceptual draft · for review"


def competency_page():
    rows = []
    overview = []
    for key, title, statement, context, evidence, methods, route, label in PRODUCT["competencies"]:
        overview.append(f'<li><a href="#{e(key)}">{e(title)}</a></li>')
        rows.append(f'''<article class="competency" id="{e(key)}">
  <div><p class="eyebrow">{e(context)}</p><h2>{e(title)}</h2><p>{e(statement)}</p></div>
  <details><summary>Evidence and methods</summary>
    <p>{e(evidence)}</p><p class="methods">{e(methods)}</p>
    <a href="{e(route)}">{e(label)}</a>
  </details></article>''')
    return site_page(COMPETENCIES, f'Competencies | {PROFILE["name"]}',
        "Technical product capabilities with engineering, academic and explicitly conceptual evidence.", f'''
<div class="shell interior">{crumb(COMPETENCIES,"Competencies")}
{intro("Technical product competencies", "Requirements, workflow and delivery decisions supported by engineering work, research and explicitly labeled case drafts.")}
<nav class="capability-index" aria-label="Competency map"><ul>{''.join(overview)}</ul></nav>
<div>{''.join(rows)}</div>
<div class="actions"><a class="button secondary" href="{PLAYBOOK}">See the product playbook</a>
<a href="{FLAGSHIP}">Review the ERP pilot draft</a></div>
{links(COMPETENCIES)}</div>''')


def approach_page():
    rows = "".join(f'''<li><div><h2>{e(stage)}</h2><p>{e(objective)}</p></div>
    <div><p class="eyebrow">Decision and collaboration</p><p>{e(decision)}</p></div>
    <div><p class="eyebrow">Output</p><p>{e(output)}</p><a href="{e(url)}">{e(label)}</a></div></li>'''
    for stage, objective, output, decision, url, label in PRODUCT["playbook"])
    return site_page(PLAYBOOK, f'Product approach | {PROFILE["name"]}',
        "An applied technical product management playbook from discovery to improvement.", f'''
<div class="shell interior">{crumb(PLAYBOOK,"Product approach")}
{intro("How I approach technical products", "Seven steps from a workflow problem to a release decision. Each step links to delivered engineering work or a clearly labeled conceptual draft.")}
<ol class="playbook">{rows}</ol>
<div class="actions"><a class="button primary" href="{FLAGSHIP}">Read the ERP proposal</a>
<a class="button secondary" href="{COMPETENCIES}">Explore competencies</a></div></div>''')


def flagship():
    route = FLAGSHIP
    toc = "".join(f'<li><a href="#{e(section["id"])}">{e(section["title"])}</a></li>' for section in PRODUCT["flagship"])
    sections = []
    for item in PRODUCT["flagship"]:
        table = matrix(item["headers"], item["rows"], "Illustrative artifact for the proposed pilot.") if "rows" in item else ""
        if example := item.get("secondary"):
            table += matrix(example["headers"], example["rows"], "Fictional inputs for comparing candidate scope. These are not company estimates.")
        sections.append(f'<section id="{e(item["id"])}"><h2>{e(item["title"])}</h2><p>{e(item["copy"])}</p>{table}</section>')
    return site_page(route, f'ERP approval pilot | {PROFILE["name"]}', "An independent conceptual ERP approval pilot with requirements, rollout and measurement artifacts.", f'''
<div class="shell interior">{crumb(route,"ERP proposal",("lab/index.html","Product Lab"))}
{intro("Contract changes without approval rework", "A proposed ERP pilot for project engineers and commercial reviewers handling contract changes.", LAB_DRAFT)}
<aside class="note"><strong>Proposal status</strong><p>Fictional workflow and assumptions. This draft is for review and makes no claims about employer processes or delivered results.</p></aside>
{flow([("Draft","Preserve changes and validate the contract reference"),("Review","Assign an eligible reviewer and record their decision"),("Learn","Compare review time, rework and audit coverage")],"Proposed workflow for the fictional pilot.")}
<div class="interior-grid"><nav class="toc" aria-label="Case contents"><h2>On this page</h2><ol>{toc}</ol></nav>
<div class="story">{''.join(sections)}</div></div>
<div class="actions"><a class="button primary" href="erp-approval-brief.txt" download>Download pilot brief</a>
<a class="button secondary" href="enterprise-prioritization.html">See prioritization exercise</a></div></div>''')


def flagship_text():
    lines = ["Contract changes without approval rework", LAB_DRAFT,
             "Fictional workflow and assumptions. No claims about employer processes or delivered results."]
    for item in PRODUCT["flagship"]:
        lines.extend(("", item["title"], item["copy"]))
        if "rows" in item:
            lines.extend((" | ".join(item["headers"]), *(" | ".join(row) for row in item["rows"])))
        if example := item.get("secondary"):
            lines.extend((" | ".join(example["headers"]), *(" | ".join(row) for row in example["rows"])))
    return "\n".join(lines) + "\n"


def engineering_page(item):
    route = item["route"]
    p = prefix(route)
    copy = "".join(f'<section><h2>{e(title)}</h2><p>{e(body)}</p></section>' for title, body in item["sections"])
    public = f'<a class="button secondary" href="{e(item["url"])}">View source repository</a>' if "url" in item else ""
    return site_page(route, f'{item["title"]} | {PROFILE["name"]}', item["lede"], f'''
<div class="shell interior">{crumb(route,"Engineering evidence",("work/index.html","Work"))}
{intro(item["title"],item["lede"],item["classification"])}
<p class="note"><strong>Engineering foundation.</strong> {e(item["stack"])}</p>
{flow(item["flow"], "Conceptual view of the implemented system.")}
<div class="story readable">{copy}</div>
<div class="actions"><a class="button primary" href="{p}{COMPETENCIES}#{e(item["competency"])}">View related competency</a>{public}</div></div>''')


def functional_experience():
    entries = "".join(f'<article><h3>{e(title)}</h3><p>{e(copy)}</p><a href="{e(url)}">View evidence</a></article>'
                      for title, copy, url in PRODUCT["functional"])
    return f'''<section class="section" id="product-contributions">
<div class="section-head"><h2>Product contributions in engineering roles</h2><a href="{COMPETENCIES}">Competency map</a></div>
<div class="skills-grid">{entries}</div></section>'''
