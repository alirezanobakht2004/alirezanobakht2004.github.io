# Portfolio V8 implementation report

V8 builds one Technical Product Manager hiring case around shipped software. The candidate’s employer titles and engineering contributions remain visible. The homepage leads with on-device Offline Survey validation, and the second shipped case explains Hiro’s role and device ownership rules. Jira and Scrum appear in the first-screen navigation and the first page of the resume. The product methods explain how to do the work, with independent Workbench exercises identified at the point of use.

## Portfolio changes

| Surface | V8 changes |
| --- | --- |
| [Home](../index.html) | Opens with the product role, .NET and Java, a direct Offline Survey decision link, and shortcuts to Jira and Scrum, the stacks, contact and the resume. The first evidence section pairs Offline Survey and Hiro. The portrait now appears on About. |
| [Work](../work/index.html) | Shipped decisions precede independent project and decision examples. Offline Survey explains local validation, persistence, field correction and later sync. Hiro shows server-side enforcement and the operational dashboard. Alternative comparisons are framed as retrospective, and contribution is scoped to the work performed. |
| [Experience](../experience.html) | Leads with Top Tec and Hiromap in career order, using employer titles and concrete application changes. The proof links connect the roles to Offline Survey and Hiro. |
| [Competencies](../competencies.html) and [Product playbook](../approach.html) | Preserve eight pillars and 20 domains. Jira and Scrum have a direct entry point. Backlog refinement, Sprint Planning, criteria, delivery and outcome measurement have practical examples or links. The ERP exercise presents a proposed backlog, roadmap, stakeholder handoffs, rollout, and a median and p90 KPI with baseline and audit guardrails. |
| [Engineering](../engineering.html) | Gives .NET and Java direct destinations and connects stack details to employer work, APIs, system design and inspectable projects. |
| [Workbench](../lab/index.html) | Refers readers to shipped work and links six practice artifacts, including the Jira-ready CSV, requirements and KPI proposal. The detailed ERP case has shortcuts and return links. |
| [About](../about.html) | Carries the portrait and supports the single product profile with engineering history and research. |

The owner confirms practical Jira and Scrum experience. Employer-specific board ownership, Scrum facilitation, historical KPI or OKR performance, and ownership of employer product strategy require further evidence. A private confirmation matrix holds prompts, conditional language and supporting artifact suggestions.

## Resume review

Three private two-page A4 prototypes used the same V8 content and reading order.

| Prototype | Visual treatment | Review |
| --- | --- | --- |
| Executive Technical Product Editorial | Serif name, navy masthead rule, restrained teal accents and single-column employer blocks. | Selected for the clearest distinction between identity, employer evidence and linked decision titles in color and grayscale. |
| Modern Technical Product | Sans-serif name, tinted contact band and stronger section markers. | The bolder header and band competed with the employer headings in fast scans. |
| Premium Swiss Professional Minimalism | Monochrome emphasis and sparse divider system. | Clean print geometry. The linked decisions and supporting text were harder to distinguish at a glance. |

Both pages were rendered at 952 × 1348 and visually reviewed. Page one contains the professional summary, Top Tec, Hiromap and the product delivery section. Page two starts with the two shipped decisions, then presents the stack, projects, teaching, education and research. The main body in the V8 render ends at approximately y=1068 and y=1218, leaving 21% and 10% of page height below those points before counting the folio. The V6 audit measured about 5% and 27%. The Ghalamchi role now sits under Additional Experience. Page numbers remain at the bottom right, outside the text export. Long entries and both grayscale pages remain readable.

The [HTML resume](../assets/resumes/alireza-nobakht-technical-product-resume.html), [PDF](../assets/resumes/alireza-nobakht-technical-product-resume.pdf) and [plain text](../assets/resumes/alireza-nobakht-technical-product-resume.txt) match in content and reading order. The canonical PDF has two A4 pages, seven embedded font resources and 11 matching hyperlink destinations. The extraction test measures readable sequential text and content parity. Results from employer ATS platforms are unknown.

## Browser regression

The comparison uses the published V6 audit and a frozen pre-change V7 package. The V8 browser runs used a local HTTP server in Chromium. Recorded before-and-after images cover home, major routes and resized text.

| Check | Observed result |
| --- | --- |
| Six reference sizes | 22 routes at 320 × 720, 390 × 844, 768 × 1024, 1024 × 768, 1440 × 900 and 1920 × 1080. Across 132 runs, 37 navigations returned HTTP 200 and 95 returned expected cache revalidations (304). No horizontal overflow, console errors or failed requests were recorded in this capture. |
| Visual capture | 132 full-page images, including supplemental full-height captures of the long ERP case at 320, 390 and 768, plus 12 additional theme images. Desktop and mobile home, primary sections, the cases and resume were visually reviewed. |
| Text resize | 44 runs at 200% root text size, covering all 22 routes at 320 and 390 pixels. All stayed within the viewport, including the HTML resume and the ERP backlog. |
| Accessibility | 88 axe scans at 390 and 1440 in both system themes across the 22 routes, with zero reported violations. Manual keyboard checks covered the skip link and all 20 disclosures. This is sampled browser coverage. |
| Real interaction | 20 groups passed, including all six mobile nav items, the Offline decision, Jira, the backlog and measurement shortcuts, both system themes and real downloads. The homepage and HTML resume delivered byte-identical copies of the canonical PDF. The CSV and brief downloaded successfully. |
| Link checks | 145 internal destinations returned 200. Three deliberately invalid URLs returned the expected local server 404. Of 13 external destinations, 11 returned 200, the DOI resolved to IEEE with 202, and LinkedIn could not be verified because it blocked the automated session (999). |
| Packaging | Generated content, canonical URLs, schema, links, sitemap, assets, legacy redirect definitions and resume validation passed. Chromium followed both legacy stack-specific resume URLs to the canonical TPM resume. A stale V7 PDF failed the V8 text parity check. The public staging script produced a clean package outside the checkout. The local server does not simulate GitHub Pages’ custom response for unknown URLs. |

At 390 px and 200% text, the published V6 audit and local V7 reproduced widths of 477 px on Competencies, 418 px on Engineering and 417 px on Experience. V8 measured 390 px on each. Flexible grid tracks and long tokens now wrap without hiding overflow. At ordinary 390 × 844, the home decision link occupied y=779–805.

### Lighthouse

One local Chromium run per page used Lighthouse’s mobile profile. Live V6 and local V8 run over different network paths, so the latency figures do not establish a production improvement.

| Local route | Performance | Accessibility | Best practices | SEO | LCP | CLS | TBT |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Home | 100 | 100 | 100 | 100 | 903 ms | 0 | 0 ms |
| Competencies | 100 | 100 | 100 | 100 | 904 ms | 0 | 2.5 ms |
| HTML resume | 100 | 100 | 100 | 100 | 751 ms | 0 | 0 ms |

## Scripted recruiter journeys

Three independent browser sessions started from home at 390 × 844. The clocks ran to 180 seconds. These are simulated navigation paths with captured states, without human participants.

| Checkpoint | Technical Product Manager | .NET engineering | Java engineering |
| --- | --- | --- | --- |
| 10 seconds | TPM headline, Jira and Scrum shortcut, and on-site correction summary visible on home. | .NET is named and the stack shortcut is visible. | Java is named and the stack shortcut is visible. |
| 30 seconds | At the Offline decision, with the delivered behavior and individual contribution in view. | Stack section gives C#, ASP.NET Core, SQL Server, EF Core and direct links to Top Tec, Hiro and Tender. | Java section gives Spring Boot, Android, Hibernate, PostgreSQL/PostGIS, offline capture and links to both projects. |
| 60 seconds | At the Jira and Agile operating model, with Scrum, Kanban, issue relationships and backlog practices visible. | At Hiro, seeing the professional role and operational scope. Following the case reveals APIs, authorization and integration details. | At Geospatial, seeing Spring Boot, spatial ingestion and the database stack. |
| 3 minutes | Resume and actual employer roles visible after inspecting the proposed Jira backlog, KPI measure and roadmap. Stakeholder and OKR practices appear in the linked case. Historical Jira ownership and results remain unverified. | Unified resume reinforces employer use of C#, ASP.NET Core, persistence and the specific backend roles. Architecture and the Tender and LedgerFlow projects are under Technical Expertise and Selected Projects. | Resume skills show Spring Boot, Android, Hibernate and PostgreSQL/PostGIS, with Geospatial and the offline decision in the same resume. |

The TPM path reaches a shipped decision with one click and the Jira playbook with one click from home. Its deepest evidence gap is historical product ownership and measurement. The engineering paths retain explicit stack navigation and project proof within the unified TPM profile.

## Reproduce

Run the build checks and open Chromium using the [README commands](../README.md#update-content-and-generate). The private validation bundle contains the browser scripts, captured JSON, before-and-after images, design prototypes and downloaded files. The browser run used Chrome at its standard Windows install path, Node 26.13.1, Puppeteer Core 25.19.0, axe-core 4.14.1 and Lighthouse 13.6.0. Install the packages with `npm install puppeteer-core@25.19.0 axe-core@4.14.1 lighthouse@13.6.0` in a separate scratch Node directory. In the private script directory, substitute that absolute path for `SCRATCH` and the validation bundle path for `EVIDENCE`.

~~~powershell
$env:V8_SITE = 'http://127.0.0.1:8000/'
node .\chromium-regression.cjs SCRATCH EVIDENCE inventory
node .\chromium-regression.cjs SCRATCH EVIDENCE capture
node .\chromium-regression.cjs SCRATCH EVIDENCE links
node .\text-resize-regression.cjs SCRATCH EVIDENCE $env:V8_SITE v8
node .\interaction-regression.cjs SCRATCH EVIDENCE $env:V8_SITE
node .\recruiter-journeys.cjs SCRATCH EVIDENCE tpm $env:V8_SITE
node .\recruiter-journeys.cjs SCRATCH EVIDENCE dotnet $env:V8_SITE
node .\recruiter-journeys.cjs SCRATCH EVIDENCE java $env:V8_SITE
node .\performance.cjs SCRATCH EVIDENCE performance
~~~

V8 was validated in the local checkout. The live site remains on V6 until an authorized release. After deployment, use the documented live parity check and retest the custom 404 and the public PDF.
