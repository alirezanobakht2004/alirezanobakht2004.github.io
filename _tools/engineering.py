"""Engineering expertise and implementation evidence."""
from editorial import crumb, flow, intro, links
from site_shared import PROFILE, e, site_page

ENGINEERING = "engineering.html"

STACKS = (
    ("dotnet", ".NET and C#",
     "I build ASP.NET Core Web APIs and business applications. At Top Tec I use Entity Framework Core and SQL Server for application and persistence changes. In Hiro I used Dapper and MediatR to shape SQL-backed operations, with role and device ownership checks at the backend.",
     (("EPC ERP at Top Tec", "experience.html#top-tec"), ("Hiro operations", "hiro-operations-management-platform.html"), ("Tender API and tests", "work/tender-management.html"))),
    ("java", "Java and Spring Boot",
     "I build Spring Boot REST services and Java/Android applications. My work covers Hibernate and PostgreSQL/PostGIS for data ingestion and spatial queries, integration with interactive clients, and resilient capture, validation and synchronization.",
     (("Geospatial data services", "work/geospatial.html"), ("Offline Survey", "work/offline-survey.html"))),
)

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
        f'<section id="{key}"><h2>{e(name)}</h2><p>{e(copy)}</p>'
        + ''.join(f'<a href="{e(url)}">{e(label)}</a>' for label, url in evidence) + '</section>'
        for key, name, copy, evidence in STACKS
    )
    practices = ''.join(
        f'<article><h3>{e(title)}</h3><p>{e(copy)}</p><a href="{e(route)}">{e(label)}</a></article>'
        for title, copy, route, label in PRACTICES
    )
    return site_page(ENGINEERING, f'Engineering Expertise | {PROFILE["name"]}',
        "Hands-on C#/.NET and Java engineering across APIs, data systems, integrations, architecture and reliability.", f'''
<div class="shell interior">{crumb(ENGINEERING, "Engineering")}
{intro("Engineering expertise", "I build .NET and Java software, design APIs and model system behavior. I start with what users need to do, who can act and how the system should recover when something fails.")}
<nav id="stacks" class="quick-links" aria-label="Jump to a stack">
  <a href="#dotnet">.NET and C#</a><a href="#java">Java and Spring Boot</a>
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
{links(ENGINEERING)}<p class="evidence-contact"><a href="index.html#contact">Contact Alireza</a></p>
</div>''')
