# Portfolio V4 implementation report

## Deployment baseline

Local main and origin/main were aligned at V3 commit 3194836 before editing. GitHub reported a successful Pages workflow for that commit. Cache-busted requests to the live homepage, Work, Experience, About, Product Lab and PDF returned HTTP 200 and matched the checkout byte-for-byte. I did not reproduce the reported source/deployment discrepancy. The public Pages settings API returned 404 without authentication, so the workflow and live outputs were the observable deployment evidence.

## Changes

- The homepage uses a deep teal editorial split, compact identity and career evidence, and links to product contributions and the resume. Eleven capabilities have evidence-linked explanations and progressive disclosure. The seven-stage playbook identifies an objective, decision and output at each step.
- Experience foregrounds product contributions from engineering work while retaining actual titles and dates. Top Tec is scoped to documented EPC ERP engineering and selected commercial processes. Hiromap describes workflow contracts, role and ownership checks, dashboard signals, offline validation and connected-device behavior.
- Product Evidence Lab retains the existing routes. The flagship ERP proposal brings together discovery prompts, PRD traceability, an illustrative RICE model, outcome roadmap, delivery and UAT gates, KPI tree, business value model and integration boundaries. It has a downloadable text brief. The scenario and outcomes are clearly labeled as a fictional draft for review, with no employer or personal delivery credit.
- Hiro and Offline Survey now show their core workflow beside the delivered outcome. The four original cases link to relevant competencies. Geospatial, LedgerFlow and TinyML have dedicated engineering/program evidence pages. The peer-reviewed publication record already verified in V3 remains in the academic section.
- The ATS-oriented resume stays single-column across two A4 pages, with grouped competencies, broader Top Tec and Hiromap evidence and distinct Java and .NET experience. The HTML and shared JSON are editable. The existing export pipeline regenerates PDF and plain text.
- New public data lives in _content/product.json. The existing generator renders the new pages through _tools/product.py. No framework or runtime dependency was introduced. The social asset and sitemap were regenerated.

## Five refinement passes

| Pass | Change and resulting check |
| --- | --- |
| Career positioning | Replaced transition-first copy with statements about current capabilities. Kept Technical Product Manager as the resume target and original titles in the employment timeline. |
| Experience recovery | Compared original resume and case materials with V3. Expanded independently supportable .NET, Java and operational contributions. Kept company outcomes and internal rules out of the portfolio. |
| Capability coverage | Added eleven competency topics, the lifecycle sequence, engineering case pages and an independent ERP proposal. Linked real, academic and draft evidence according to context. |
| Visual and UX | Compared saved V3 browser views with V4 at desktop, tablet and mobile sizes. Redesigned the hero and added responsive capability, lifecycle and artifact layouts. After visual review, moved Hiro and Offline Survey diagrams beside the key outcome. |
| Employer and interview | Reviewed recruiter, product and engineering routes. Clarified resume target, added playbook and flagship entry points from Competencies, and prepared separate private evidence, confirmation, job and interview matrices. |

## Actual validation

| Check | Result |
| --- | --- |
| Generated files and static QA | 19 public HTML routes checked, including canonical links, JSON-LD, assets, fragment links, sitemap, redirects and artifact download targets. |
| Browser | Chrome checked 18 user-facing pages at 320, 375, 390, 430, 768, 1024, 1280, 1440 and 1920 px, and at 844 × 390 landscape. No horizontal overflow or browser runtime errors in that run. |
| Interactions and routes | Verified experience to resume/PDF, Work to case and adjacent project, Lab to flagship and companion draft, keyboard skip link, keyboard expansion of competency details, playbook step count and draft download. |
| Accessibility | axe found no violations in 36 mobile scans across both system schemes and 36 additional tagged checks at mobile and desktop sizes. This is automated evidence rather than compliance certification. |
| Lighthouse | Final local Chrome mobile simulation gave 100 each for Performance, Accessibility, Best Practices and SEO. LCP 0.90 s, CLS 0, TBT 0 ms. V3’s archived local baseline reported LCP 0.75 s. These are lab snapshots, not production metrics. INP was unavailable. |
| Resume | Two A4 pages rendered and inspected. Extraction preserved heading order and matched the text export. Seven external links were checked as PDF annotations. |
| Privacy | Common credential-pattern scan returned no matches. Internal records, the interview and evidence matrices, and screenshots were stored outside the public repository. |

## Limits and maintenance

The evidence supports scoped Top Tec professional work and an independent ERP draft. It does not establish formal roadmap ownership, named internal feature details, historical interviews or quantified releases. The private checklist records what needs confirmation. Conceptual drafts need personal review before being cited as demonstrated work. No DOCX was produced without a reliable Word-layout validation pipeline. Testing used Chrome emulation and axe rather than a full physical-device or assistive-technology review.

Follow the [maintenance commands](../README.md#update-content-and-generate) to update facts, content and artifacts. V4 was prepared locally and has not been pushed or deployed.
