"""Evidence-linked product capability, playbook and case layouts."""
import json

from editorial import crumb, flow, intro, links, matrix
from site_shared import PROFILE, ROOT, e, prefix, site_page

PRODUCT = json.loads((ROOT / "_content/product.json").read_text(encoding="utf-8"))
CAPABILITIES = json.loads((ROOT / "_content/capabilities.json").read_text(encoding="utf-8"))
FLAGSHIP = "lab/erp-approval.html"
COMPETENCIES = "competencies.html"
PLAYBOOK = "approach.html"
AI_DRAFT = "lab/ai-assist.html"
LAB_DRAFT = "Independent conceptual draft · for review"


def competency_page():
    groups = []
    for pillar in CAPABILITIES["pillars"]:
        rows = []
        for domain in CAPABILITIES["domains"]:
            if domain["pillar"] != pillar["id"]:
                continue
            alias = '<span id="technical"></span>' if domain["id"] == "architecture" else ""
            rows.append(f'''<article class="competency" id="{e(domain["id"])}">
  <div>{alias}<p class="eyebrow">{e(domain["context"])}</p><h3>{e(domain["title"])}</h3><p>{e(domain["statement"])}</p></div>
  <details><summary>Application and methods<span class="visually-hidden"> for {e(domain["title"])}</span></summary>
    <p>{e(domain["application"])}</p><p class="methods">{e(domain["methods"])}</p>
    <p><strong>Output:</strong> {e(domain["deliverable"])}</p>
    <a href="{e(domain["route"])}">{e(domain["label"])}</a>
  </details></article>''')
        key = e(pillar["id"])
        groups.append(f'''<section class="pillar-section" id="{key}" aria-labelledby="pillar-{key}">
<header class="pillar-heading"><h2 id="pillar-{key}">{e(pillar["title"])}</h2>
<p>{e(pillar["summary"])}</p></header>{''.join(rows)}</section>''')
    return site_page(COMPETENCIES, f'Competencies | {PROFILE["name"]}',
        "Eight technical product management pillars and 20 capability domains, with project and artifact evidence.", f'''
<div class="shell interior">{crumb(COMPETENCIES,"Competencies")}
{intro("Technical Product Management Competencies", "Eight pillars and 20 domains. Examples show how I apply these capabilities in professional work, engineering projects, research and explicitly labeled drafts.")}
{pillar_grid('#')}
<div class="competency-groups">{''.join(groups)}</div>
<div class="actions"><a class="button secondary" href="{PLAYBOOK}">See the product playbook</a>
<a href="{FLAGSHIP}">Review the ERP pilot draft</a></div>
{links(COMPETENCIES)}<p class="evidence-contact"><a href="mailto:{e(PROFILE['email'])}">Contact Alireza</a></p></div>''')


def pillar_grid(href):
    items = ''.join(f'''<li><a href="{href}{e(pillar["id"])}">
<strong>{e(pillar["title"])}</strong><small>{e(pillar["short"])}</small></a></li>'''
                    for pillar in CAPABILITIES["pillars"])
    return f'<nav class="pillar-map" aria-label="Competency pillars"><ul>{items}</ul></nav>'


def approach_page():
    stages = CAPABILITIES["lifecycle"]
    phases = (("Understand", stages[:3]), ("Define", stages[3:7]), ("Build and release", stages[7:11]), ("Measure and improve", stages[11:]))
    stage_index = ''.join(f'<div><h2>{e(name)}</h2><ol>' + ''.join(
        f'<li><a href="#{stage.lower().replace(" ", "-")}">{e(stage)}</a></li>' for stage, *_ in steps
    ) + '</ol></div>' for name, steps in phases)
    aliases = {"Discovery": ("research",), "Agile delivery": ("delivery",), "Release": ("launch",), "Improvement": ("growth",)}
    rows = "".join(f'''<li id="{stage.lower().replace(" ", "-")}">{''.join(f'<span id="{key}"></span>' for key in aliases.get(stage, ()))}
    <div><h2>{e(stage)}</h2><p>{e(objective)}</p></div>
    <div><p class="eyebrow">Decision and collaboration</p><p>{e(decision)}</p></div>
    <div><p class="eyebrow">Output</p><p>{e(output)}</p><a href="{e(url)}">{e(label)}</a></div></li>'''
    for stage, objective, decision, output, url, label in stages)
    return site_page(PLAYBOOK, f'Product approach | {PROFILE["name"]}',
        "An applied technical product management playbook from discovery to improvement.", f'''
<div class="shell interior">{crumb(PLAYBOOK,"Product approach")}
{intro("The product development lifecycle", "From understanding the customer and deciding what to build to architecture, hands-on development, release and continuous improvement.")}
<nav class="lifecycle-phases" aria-label="Lifecycle stages">{stage_index}</nav>
<ol class="playbook">{rows}</ol>
<div class="actions"><a class="button primary" href="{FLAGSHIP}">Read the ERP proposal</a>
<a class="button secondary" href="{COMPETENCIES}">Explore competencies</a></div></div>''')


def flagship():
    route = FLAGSHIP
    toc = "".join(f'<li><a href="#{e(section["id"])}">{e(section["title"])}</a></li>' for section in PRODUCT["flagship"])
    sections = []
    for item in PRODUCT["flagship"]:
        table = matrix(item["headers"], item["rows"], item.get("caption", "Illustrative artifact for the proposed pilot.")) if "rows" in item else ""
        if example := item.get("secondary"):
            table += matrix(example["headers"], example["rows"], example["caption"])
        workflow = flow(item["flow"], "BPMN-style view of a fictional workflow with its validation gateway and return path.") if "flow" in item else ""
        sections.append(f'<section id="{e(item["id"])}"><h2>{e(item["title"])}</h2><p>{e(item["copy"])}</p>{workflow}{table}</section>')
    return site_page(route, f'ERP approval pilot | {PROFILE["name"]}', "An independent conceptual ERP approval pilot with requirements, rollout and measurement artifacts.", f'''
<div class="shell interior">{crumb(route,"ERP proposal",("lab/index.html","Product Workbench"))}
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
        if "flow" in item:
            lines.extend(" — ".join(node) for node in item["flow"])
        if "rows" in item:
            lines.extend((item.get("caption", "Illustrative artifact for the proposed pilot."), " | ".join(item["headers"]), *(" | ".join(row) for row in item["rows"])))
        if example := item.get("secondary"):
            lines.extend((example["caption"], " | ".join(example["headers"]), *(" | ".join(row) for row in example["rows"])))
    return "\n".join(lines) + "\n"


def competency_links(keys, route):
    titles = {entry["id"]: entry["title"] for entry in CAPABILITIES["domains"]}
    p = prefix(route)
    return ''.join(f'<a href="{p}{COMPETENCIES}#{e(key)}">{e(titles[key])}</a>' for key in keys)


def engineering_page(item):
    route = item["route"]
    copy = "".join(f'<section><h2>{e(title)}</h2><p>{e(body)}</p></section>' for title, body in item["sections"])
    public = f'<a class="button secondary" href="{e(item["url"])}">View source repository</a>' if "url" in item else ""
    return site_page(route, f'{item["title"]} | {PROFILE["name"]}', item["lede"], f'''
<div class="shell interior">{crumb(route,"Engineering evidence",("work/index.html","Work"))}
{intro(item["title"],item["lede"],item["classification"])}
<p class="note"><strong>Engineering foundation.</strong> {e(item["stack"])}</p>
{flow(item["flow"], "Conceptual view of the implemented system.")}
<div class="story readable">{copy}</div>
<nav class="actions related-competencies" aria-label="Related competencies">{competency_links(item["competencies"], route)}</nav>
<div class="actions">{public}<a href="index.html">All work</a></div></div>''')


def functional_experience():
    entries = "".join(f'<article><h3>{e(title)}</h3><p>{e(copy)}</p><a href="{e(url)}">View evidence</a></article>'
                      for title, copy, url in PRODUCT["functional"])
    return f'''<section class="section" id="product-contributions">
<div class="section-head"><h2>Product contributions in engineering roles</h2><a href="{COMPETENCIES}">Competency map</a></div>
<div class="skills-grid">{entries}</div></section>'''


def workbench_collections():
    entries = (
        ("Strategy", "Vision, opportunity comparison and the economics of a narrow pilot.", "erp-approval.html#strategy", "Open strategy brief"),
        ("Discovery", "Research questions, jobs to be done, journey and assumption checks.", "erp-approval.html#discovery", "Open discovery plan"),
        ("Requirements", "Business boundaries, PRD, stories, acceptance behavior and traceability.", "erp-approval.html#requirements", "Open requirements matrix"),
        ("Planning", "Now / Next / Later roadmap, dependencies and a worked RICE comparison.", "erp-approval.html#roadmap", "Open roadmap and scope"),
        ("Delivery", "Scrum sprint goal, product backlog, UAT and rollout gates.", "erp-approval.html#sprint", "Open sprint and release planning"),
        ("Analytics", "KPI tree, baseline, events, comparison design and guardrails.", "erp-approval.html#measurement", "Open measurement plan"),
        ("Business and growth", "Option economics, pilot launch, onboarding and adoption checkpoints.", "erp-approval.html#launch", "Open adoption plan"),
        ("Technical product", "Versioning, sandbox access, failure contracts and developer onboarding.", "api-product-brief.html", "Open API brief"),
        ("AI product", "Rules versus an assistive model, evaluation slices and human approval.", "ai-assist.html", "Open AI evaluation draft"),
    )
    rows = ''.join(f'<article><h3>{e(title)}</h3><p>{e(copy)}</p><a href="{e(url)}">{e(label)}</a></article>'
                   for title, copy, url, label in entries)
    return f'<section class="section" aria-labelledby="artifact-title"><div class="section-head"><h2 id="artifact-title">Artifact collections</h2></div><div class="workbench-index">{rows}</div></section>'


def ai_page():
    gates = matrix(["Check", "Evaluate", "Decision"], [
        ["Correctness", "Compare top suggestion with a reviewer-labeled reference; segment by change type and missing context.", "Prefer rules if useful suggestions do not justify the additional errors and cost."],
        ["Safe abstention", "Use ambiguous, missing and inaccessible references; verify a manual path remains available.", "Disable suggestions if scope violations or unsafe guesses survive tests."],
        ["Latency and cost", "Compare p95 suggestion latency and cost per accepted suggestion with the rules-only path.", "Keep suggestions optional and preserve manual entry if the dependency is slow or unavailable."],
        ["Human control", "Review override behavior and inspect logged suggestion, reviewer action and model version.", "No automatic approval or permanent write. Require reviewer action."]
    ], "Proposed evaluation rubric. No model, company or customer measurements are claimed.")
    return site_page(AI_DRAFT, f'AI reference assist | {PROFILE["name"]}', "Conceptual evaluation plan for an assistive reference suggestion in an ERP approval pilot.", f'''
<div class="shell interior">{crumb(AI_DRAFT,"AI evaluation",("lab/index.html","Product Workbench"))}
{intro("Should an AI assist suggest contract references?", "An experiment plan for the same fictional ERP approval pilot. Compare rules-only lookup with an optional suggestion before expanding scope.", LAB_DRAFT)}
<div class="note"><strong>Product decision.</strong><p>Start with rules and search. Test a model only if ambiguity still causes meaningful rework and the pilot can measure improvement safely.</p></div>
{flow([("Find candidates","Use only references the current role can view"),("Suggest or abstain","Leave manual entry available if evidence is weak"),("Human review","Require confirmation and record the final choice")], "Conceptual human-in-the-loop workflow.")}
<div class="story">
<section><h2>Data and feasibility</h2><p>Use de-identified or synthetic request descriptions and authorized reference candidates. Keep the evaluation set separate by project and time. Begin with a rules-only baseline and compare on the same held-out slices. The model reads candidate context within the user’s scope and cannot write the contract reference.</p></section>
<section><h2>Evaluation and risk gates</h2>{gates}</section>
<section><h2>Pilot and fallback</h2><p>Run offline evaluation before a limited opt-in comparison with the baseline. Review helpfulness, incorrect suggestions, override rate and operator time. Let operations turn off suggestions immediately. Investigate scope failures before any re-enable decision, and keep the manual path available throughout.</p></section>
</div><div class="actions"><a class="button secondary" href="erp-approval.html">Return to the ERP pilot</a><a href="../work/tinyml.html">View academic AI evidence</a></div></div>''')
