"""Evidence-linked product capability, playbook and case layouts."""
import json

from editorial import crumb, flow, intro, links, matrix
from operations import backlog_artifact, operating_model
from site_shared import PROFILE, ROOT, e, prefix, site_page

PRODUCT = json.loads((ROOT / "_content/product.json").read_text(encoding="utf-8"))
CAPABILITIES = json.loads((ROOT / "_content/capabilities.json").read_text(encoding="utf-8"))
FLAGSHIP = "lab/erp-approval.html"
COMPETENCIES = "competencies.html"
PLAYBOOK = "approach.html"
AI_DRAFT = "lab/ai-assist.html"
LAB_DRAFT = "Independent product exercise"


def competency_page():
    groups = []
    for pillar in CAPABILITIES["pillars"]:
        rows = []
        for domain in CAPABILITIES["domains"]:
            if domain["pillar"] != pillar["id"]:
                continue
            alias = '<span id="technical"></span>' if domain["id"] == "architecture" else ""
            rows.append(f'''<article class="competency" id="{e(domain["id"])}">
  <div>{alias}<p class="eyebrow">{e(domain["evidenceType"])}</p><h3>{e(domain["title"])}</h3>
    <p>{e(domain["application"])}</p><a href="{e(domain["route"])}">{e(domain["label"])}</a></div>
  <details><summary>Methods and deliverable<span class="visually-hidden"> for {e(domain["title"])}</span></summary>
    <p>{e(domain["statement"])}</p><p class="methods">{e(domain["methods"])}</p>
    <p><strong>Output.</strong> {e(domain["deliverable"])}</p>
  </details></article>''')
        key = e(pillar["id"])
        groups.append(f'''<section class="pillar-section" id="{key}" aria-labelledby="pillar-{key}">
<header class="pillar-heading"><h2 id="pillar-{key}">{e(pillar["title"])}</h2>
<p>{e(pillar["summary"])}</p></header>{''.join(rows)}</section>''')
    return site_page(COMPETENCIES, f'Competencies | {PROFILE["name"]}',
        "Eight technical product management pillars and 20 capability domains, with project and artifact evidence.", f'''
<div class="shell interior">{crumb(COMPETENCIES,"Competencies")}
{intro("Technical Product Management Competencies", "Eight pillars and 20 domains across the product lifecycle, with examples from professional work, engineering projects, research and independent exercises.")}
<nav class="quick-links" aria-label="Start with product evidence">
  <a href="{PLAYBOOK}#jira">Jira and Scrum in practice</a>
  <a href="work/index.html#decisions">Decisions across products</a>
  <a href="{PLAYBOOK}#product-analytics">KPIs and OKRs across products</a>
</nav>
{pillar_grid('#')}
<div class="competency-groups">{''.join(groups)}</div>
<div class="actions"><a class="button secondary" href="{PLAYBOOK}">See the product playbook</a>
<a href="lab/index.html">Browse worked examples</a></div>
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
{intro("Product decisions in practice", "How I connect requirements and engineering decisions to delivery, release and measurement.")}
<nav class="quick-links" aria-label="Product work examples">
  <a href="hiro-operations-management-platform.html#decision">Hiro access decision</a>
  <a href="lab/design-handoff.html">Design handoff exercise</a>
  <a href="lab/erp-approval.html#backlog">Jira backlog and sprint scope</a>
  <a href="lab/erp-approval.html#measurement">Pilot KPI plan</a>
</nav>
{operating_model()}
{strategy_and_measurement()}
<nav class="lifecycle-phases" aria-label="Lifecycle stages">{stage_index}</nav>
<ol class="playbook">{rows}</ol>
<div class="actions"><a class="button primary" href="lab/index.html">Browse product artifacts</a>
<a class="button secondary" href="{COMPETENCIES}">Explore competencies</a></div></div>''')


def strategy_and_measurement():
    prioritization = matrix(
        ["Decision", "Methods", "What determines scope"],
        [
            ("Compare opportunities", "RICE or ICE", "Start with reach or impact hypotheses, state confidence and check whether effort changes the ranking."),
            ("Shape the first release", "MoSCoW, impact–effort and Kano", "Protect required behavior, test assumptions about user expectations and defer lower-value work."),
            ("Sequence constrained work", "Cost of Delay and WSJF", "Make urgency and dependencies visible. In WSJF, weigh the cost of delay against job size."),
            ("Resolve competing trade-offs", "Weighted decision matrix", "Agree on criteria and weights, then test whether changing an uncertain assumption changes the decision."),
        ],
        "Use a decision tool that fits the question. Record its assumptions and revisit them with new evidence.",
    )
    measurement = matrix(
        ["Product context", "Outcome to track", "Leading signals and guardrails"],
        [
            ("Onboarding funnel", "Retention of activated users by signup cohort", "Time to first valuable action and activation conversion. Watch satisfaction and support contacts."),
            ("Multi-step workflow", "Median and p90 time to a completed decision", "Queue age and rework. Guard against missing audit records, bad data and permission failures."),
            ("Developer API", "Integrations reaching a successful recurring workflow", "First successful call and time to integration. Track error rates, data quality and reliability."),
        ],
        "Illustrative measures for different products. The baseline and key-result target depend on the use case.",
    )
    return f'''
<section class="section" aria-labelledby="priorities-framework-title">
  <div class="section-head"><h2 id="priorities-framework-title">Make priorities explicit</h2><a href="lab/enterprise-prioritization.html">Worked prioritization example</a></div>
  <p class="readable">Compare user value, business impact, feasibility, dependencies and risk. Include the cost of technical debt or leaving a workflow broken. Set a roadmap milestone with a decision gate and revisit it when the evidence changes.</p>
  {prioritization}
</section>
<section class="section" id="product-analytics" aria-labelledby="product-analytics-title">
  <div class="section-head"><h2 id="product-analytics-title">KPIs, OKRs and product analytics</h2></div>
  <p class="readable">Use a North Star Metric when recurring user value can be measured consistently. For a release, state the objective, define the metric and denominator, capture the baseline and use it to set a time-bound key result. Measure user and business outcomes alongside delivery, reliability and data quality.</p>
  {measurement}
  <p class="readable">Use funnels to locate drop-off and cohorts to compare adoption or retention over time. Use an A/B test when assignment and sample size support it. Otherwise use comparable cohorts and document uncertainty, including seasonality or intake changes. Review the outcome and guardrails before deciding to expand, iterate or pause.</p>
</section>'''


def flagship():
    route = FLAGSHIP
    toc = "".join(f'<li><a href="#{e(section["id"])}">{e(section["title"])}</a></li>' +
                  ('<li><a href="#backlog">Jira-ready Product Backlog</a></li>' if section["id"] == "sprint" else "")
                  for section in PRODUCT["flagship"])
    sections = []
    for item in PRODUCT["flagship"]:
        table = matrix(item["headers"], item["rows"], item.get("caption", "Illustrative artifact for the proposed pilot.")) if "rows" in item else ""
        if example := item.get("secondary"):
            table += matrix(example["headers"], example["rows"], example["caption"])
        workflow = flow(item["flow"], "BPMN-style view of a fictional workflow with its validation gateway and return path.") if "flow" in item else ""
        back = '<p><a href="#artifacts-nav">Return to pilot artifacts</a></p>' if item["id"] in {"requirements", "sprint", "measurement", "technical"} else ""
        sections.append(f'<section id="{e(item["id"])}"><h2>{e(item["title"])}</h2><p>{e(item["copy"])}</p>{workflow}{table}{back}</section>')
        if item["id"] == "sprint":
            sections.append(backlog_artifact(PRODUCT["backlog"]))
    return site_page(route, f'ERP approval pilot | {PROFILE["name"]}', "An independent conceptual ERP approval pilot with requirements, rollout and measurement artifacts.", f'''
<div class="shell interior">{crumb(route,"ERP proposal",("lab/index.html","Product Workbench"))}
{intro("Contract changes without approval rework", "A fictional ERP pilot. Start with a reference precheck, preserve drafts, and expand only when the pilot protects auditability.", LAB_DRAFT)}
<nav class="quick-links" id="artifacts-nav" aria-label="Pilot artifact shortcuts">
  <a href="#requirements">Requirements</a><a href="#backlog">Jira backlog</a><a href="#roadmap">Roadmap</a>
  <a href="#delivery">Delivery</a><a href="#measurement">KPIs and OKR</a><a href="#technical">API specification</a>
</nav>
{flow([("Draft","Preserve changes and validate the contract reference"),("Review","Assign an eligible reviewer and record their decision"),("Learn","Compare review time, rework and audit coverage")],"Proposed workflow for the fictional pilot.")}
<div class="interior-grid pilot-layout"><nav class="toc" aria-label="Case contents"><h2>On this page</h2><ol>{toc}</ol></nav>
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
    sections = []
    for title, body in item["sections"]:
        fragment = ' id="contribution"' if title == "My contribution" else ""
        sections.append(f'<section{fragment}><h2>{e(title)}</h2><p>{e(body)}</p></section>')
    interface = (
        f'<section id="interface"><h2>React interface integration</h2><p>{e(item["interface"])}</p></section>'
        if "interface" in item else ""
    )
    public = f'<a class="button secondary" href="{e(item["url"])}">View source repository</a>' if "url" in item else ""
    return site_page(route, f'{item["title"]} | {PROFILE["name"]}', item["lede"], f'''
<div class="shell interior">{crumb(route,"Engineering evidence",("work/index.html","Work"))}
{intro(item["title"],item["lede"],item["classification"])}
<p class="note"><strong>Engineering foundation.</strong> {e(item["stack"])}</p>
{flow(item["flow"], "Conceptual view of the implemented system.")}
<div class="story readable">{interface}{''.join(sections)}</div>
<nav class="actions related-competencies" aria-label="Related competencies">{competency_links(item["competencies"], route)}</nav>
<div class="actions">{public}<a href="index.html">All work</a></div></div>''')


def functional_experience():
    entries = "".join(f'<article><h3>{e(title)}</h3><p>{e(copy)}</p><a href="{e(url)}">{e(label)}</a></article>'
                      for title, copy, url, label in PRODUCT["functional"])
    return f'''<section class="section" id="product-contributions">
<div class="section-head"><h2>Product contributions in engineering roles</h2><a href="{COMPETENCIES}">Competency map</a></div>
<div class="skills-grid">{entries}</div></section>'''


def workbench_collections():
    entries = (
        ("Product requirements document", "One workflow, clear boundaries, traceable stories and acceptance behavior.", "erp-approval.html#requirements", "Open PRD and traceability"),
        ("Jira-ready Product Backlog", "Epics, stories, tasks, dependencies, priorities and an import CSV.", "erp-approval.html#backlog", "Open backlog and CSV"),
        ("Roadmap and prioritization", "Now / Next / Later with decision gates and a worked RICE comparison.", "erp-approval.html#roadmap", "Open the roadmap"),
        ("Scrum delivery and release", "A proposed Sprint Goal, role-aware UAT, rollout and rollback.", "erp-approval.html#sprint", "Open Sprint and release plan"),
        ("KPI tree and OKR plan", "Baseline, reliable denominators, cadence and stop criteria.", "erp-approval.html#measurement", "Open the measurement plan"),
        ("Architecture and API specification", "State and audit boundaries, version checks, retries and failure contracts.", "erp-approval.html#technical", "Open architecture and API"),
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
