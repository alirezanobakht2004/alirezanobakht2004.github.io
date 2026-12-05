"""Agile operating model, product decisions and the fictional Jira backlog."""
import csv
from io import StringIO

from editorial import matrix
from site_shared import e

BACKLOG_CSV = "lab/erp-approval-backlog.csv"
GOAL = "Make one type of contract change quicker to review while preserving draft recovery, access controls and a traceable decision."


def operating_model():
    stages = (
        ("Set the direction", "Product Vision → Product Goal → outcome roadmap", "Product and stakeholders use discovery evidence and business constraints to choose the outcome and capture a baseline."),
        ("Shape the work", "Ordered Product Backlog → epic → user story → acceptance criteria", "Clarify what changes for the user, what must stay true, and which dependencies could change scope. Link the PRD, Jira item and API behavior."),
        ("Build and inspect", "Sprint Planning → implementation → testing and validation → Sprint Review", "Plan against capacity and risks. Inspect the working Increment with stakeholders and record what should change in the backlog."),
        ("Release and adapt", "Release → KPI measurement → feedback → backlog adaptation", "Compare workflow outcomes and guardrails to the baseline. Adjust priorities or stop the rollout if the evidence warrants it."),
    )
    phases = ''.join(f'<li><h3>{e(title)}</h3><p class="model-sequence">{e(sequence)}</p><p>{e(body)}</p></li>'
                     for title, sequence, body in stages)
    return f'''
<section class="section" id="operations" aria-labelledby="ops-title">
  <div class="section-head"><h2 id="ops-title">Agile Delivery &amp; Product Operations</h2></div>
  <ol class="operating-model">{phases}</ol>
  <p class="model-return">Release and Sprint Review feedback can change the backlog, roadmap or Product Goal.</p>
  <div class="story">
    <section id="jira"><h3>How I use Jira and Scrum to shape a sprint</h3>
      <p>When a workflow change reached development, I learned to trace it through the user action, the governing rule and the records it touched. For a change to a contract workflow, for example, it is useful to ask which state should allow an edit and what the record should preserve afterward. I use Jira and Scrum to clarify that behavior during refinement so the implementation and the acceptance check describe the same change.</p>
      <p>In the partner API brief, I used the same approach to scope a release around a partner making their first successful request. The sandbox, status read and documented errors support that goal. In the approval-flow exercise, the proposed sprint instead focuses on submitting a complete request, with draft recovery and reference lookup identified as dependencies.</p>
      <p><a href="lab/api-product-brief.html">Read the partner API brief</a> · <a href="lab/erp-approval.html#backlog">Inspect the Jira backlog</a> · <a href="lab/design-handoff.html">Follow the Figma–Jira–API handoff</a> · <a href="https://scrumguides.org/scrum-guide.html">Official Scrum Guide</a></p></section>
  </div>
</section>'''


def issue(item_id):
    return f"DEMO-{item_id:02}"


def backlog_csv(items):
    output = StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("Work item ID", "Work type", "Parent", "Summary", "Description", "Priority", "Fix Version/s", "Story Points"))
    for row in items:
        deps = ", ".join(map(issue, row["dependencies"])) or "None"
        description = (f'{issue(row["id"])}. {row["intent"]} Acceptance: {row["acceptance"]} '
                       f'Risk: {row["risk"]}. Proposed scope: {row["scope"]}. Dependencies: {deps}.')
        writer.writerow((row["id"], row["type"], row["parent"] or "", row["summary"], description,
                         row["priority"], row["release"], row["points"]))
    return output.getvalue()


def backlog_artifact(items):
    rows = []
    for item in items:
        deps = ", ".join(map(issue, item["dependencies"]))
        metadata = [item["priority"] + " priority", item["risk"] + " risk", item["release"], item["scope"]]
        if item["parent"]:
            metadata.append(f'Epic {issue(item["parent"])}')
        if item["points"]:
            metadata.append(f'{item["points"]} estimate points')
        if deps:
            metadata.append("Needs " + deps)
        rows.append((f'{issue(item["id"])} · {item["type"]} · {item["summary"]}', " · ".join(metadata),
                     item["intent"] + " Acceptance: " + item["acceptance"]))
    board = matrix(["Work item", "Planning", "Intent and acceptance"], rows,
                   "Fictional ERP backlog. Estimates and sprint candidates are illustrative.")
    return f'''
<section id="backlog"><h2>Jira-ready Product Backlog</h2>
<p><strong>Product Goal.</strong> {e(GOAL)}</p>
<p><strong>Proposed Sprint 1.</strong> DEMO-04, DEMO-05 and DEMO-06 cover a complete draft-to-submission path. The Developers would review estimates, capacity and lookup readiness in Sprint Planning.</p>
<div class="actions"><a class="button primary" href="{BACKLOG_CSV.split('/')[-1]}" download>Download Jira-ready CSV</a></div>
{board}
<h3>Jira Cloud field mapping</h3>
<p>In a sandbox, use the external CSV import. Map Work item ID, Work type, Parent, Summary, Description and Priority to the matching Jira fields. Create the Pilot 1 and Pilot 2 versions first or map them to sandbox versions. Story Points is optional and may be named differently for your project.</p>
<p>The numeric import IDs establish parent relationships, and Jira will assign new issue keys. Proposed sprint, risk and dependency notes stay in Description. Confirm board names and wire the actual dependency links in the sandbox after reviewing the import. This file has been validated locally and has not been imported into a Jira instance. <a href="https://support.atlassian.com/jira-cloud-administration/docs/import-data-from-a-csv-file/">Atlassian CSV import documentation</a>.</p>
<p><a href="#artifacts-nav">Return to pilot artifacts</a></p>
</section>'''


def decisions_markup(items):
    fields = (("Problem", "problem"), ("Options", "options"), ("Constraint", "constraint"), ("Criteria", "criteria"),
              ("Decision", "decision"), ("Trade-off and risk", "tradeoff"), ("Success signal", "success"), ("Reconsider when", "revisit"))
    return ''.join(f'''<article class="decision-record" id="decision-{index}">
<p class="eyebrow">{e(item["kind"])}</p><h3>{e(item["title"])}</h3>
<dl>{''.join(f'<div><dt>{label}</dt><dd>{e(item[key])}</dd></div>' for label, key in fields)}</dl>
<a href="../{e(item["route"])}">Read the related case</a></article>'''
                   for index, item in enumerate(items, 1))
