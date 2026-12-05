"""Engineering expertise and implementation evidence."""
from editorial import crumb, flow, intro, links
from site_shared import DATA, PROFILE, e, site_page

ENGINEERING = "engineering.html"

PRACTICES = (
    ("Architecture and integration", "I model business actions and state before defining API boundaries. Hiro uses separate command and query handlers. Tender makes lifecycle rules, permissions and errors visible through a REST/OpenAPI contract.",
     "work/tender-management.html#architecture", "Tender architecture"),
    ("Relational and spatial data", "I use SQL Server for enterprise records and PostgreSQL/PostGIS for spatial queries. For geospatial workflows, database-side spatial semantics give clients a consistent query result.",
     "work/geospatial.html", "Geospatial data platform"),
    ("Distributed workflows and messaging", "LedgerFlow separates SQL Server transactions from MongoDB read projections. RabbitMQ delivers integration events to a projection worker. A consumer still needs to understand eventual consistency and stale reads.",
     "work/ledgerflow.html", "LedgerFlow reference implementation"),
    ("Reliability and performance", "I implemented local capture and retry or resume for unstable connections. In the Reservations project, Redis caching and query changes reduce repeated work on the read path.",
     "work/multi-modal-reservations.html#architecture", "Reservations trade-offs"),
    ("Testing and authorization", "Tender pairs lifecycle and access rules with xUnit tests and OpenAPI. In Hiro, access depends on both the permitted role and device ownership.",
     "work/tender-management.html#artifacts", "Tender behavior and API checks"),
    ("Cloud and delivery", "I use Docker in independent development and work with Git and CI/CD practices. For a cloud-dependent feature I specify release gates, fallback and rollback around the dependency. The Workbench shows this as a proposed rollout.",
     "lab/erp-approval.html#delivery", "Conceptual rollout and recovery"),
    ("Embedded software and AI", "I built C++/Qt and C# diagnostics and worked with STM32-connected tools. My TinyML graduation project compares local and cloud inference under connectivity and device constraints.",
     "work/tinyml.html", "TinyML research and source"),
)


def expertise_page():
    stacks = ''.join(
        f'<section id="{e(stack["id"])}"><h2>{e(stack["title"])}</h2><p>{e(stack["details"])}</p>'
        + ''.join(f'<a href="{e(url)}">{e(label)}</a>' for label, url in stack["evidence"]) + '</section>'
        for stack in DATA["engineeringStacks"]
    )
    stack_links = "".join(f'<a href="#{e(stack["id"])}">{e(stack["label"])}</a>'
                          for stack in DATA["engineeringStacks"])
    practices = ''.join(
        f'<article><h3>{e(title)}</h3><p>{e(copy)}</p><a href="{e(route)}">{e(label)}</a></article>'
        for title, copy, route, label in PRACTICES
    )
    return site_page(ENGINEERING, f'Engineering Expertise | {PROFILE["name"]}',
        "C#/.NET and Java/Spring Boot backend engineering, React/Next.js integration, and system design evidence.", f'''
<div class="shell interior">{crumb(ENGINEERING, "Engineering")}
{intro("Engineering expertise", "I build services in .NET and Java and connect them to React and Next.js interfaces. These projects show how I translate user actions into contracts, data and failure behavior.")}
<nav id="stacks" class="quick-links" aria-label="Jump to a stack">
  {stack_links}
</nav>
<div class="engineering-grid expertise-stacks">{stacks}</div>
<section class="section" aria-labelledby="practices-title">
  <div class="section-head"><h2 id="practices-title">System design and delivery</h2></div>
  {flow([("Contract", "Define roles, validation and failure states"),
    ("Implementation", "Use the right data, service and integration boundaries"),
    ("Quality", "Test the observable workflow and account for recovery")], "Engineering decisions from product behavior to verification.")}
  <div class="practice-list">{practices}</div>
</section>
<section class="section" id="technical-projects" aria-labelledby="technical-projects-title">
  <div class="section-head"><h2 id="technical-projects-title">Technical projects and source</h2></div>
  <div class="actions"><a class="button primary" href="work/index.html">Browse technical projects</a>
  <a class="button secondary" href="{e(PROFILE["github"])}">View GitHub profile</a>
  <a href="experience.html">Professional experience</a></div>
</section>
{links(ENGINEERING)}<p class="evidence-contact"><a href="/#contact">Contact Alireza</a></p>
</div>''')
