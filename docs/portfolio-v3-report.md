# Portfolio V3 implementation report

## Baseline and positioning

The starting point was commit 0dc48a0. Chrome baseline captures covered all seven employer-facing pages at 390, 768 and 1440 px. The existing one-page PDF and live homepage were also inspected. Work and Experience had no independent destinations, the case studies were brief, and the resume compressed recent ERP work and academic evidence.

V3 communicates a target direction in technical product management and retains actual employment titles. The Top Tec entry gives ERP business context and individual .NET contributions. The Hiromap entry separates operational workflows, offline Java and device integration. Two substantive Top Tec resume bullets are supported. A standalone employer ERP case study would need more approved evidence.

## Information architecture and delivery

- Editorial homepage, dedicated Work and Experience, a rebuilt About, four expanded case studies and a Product Lab index with three exercises.
- Case studies include requirements, decision alternatives, individual contributions, implementation, outcome, reflection, proposed measurements and adjacent navigation. Workflow diagrams, tables and Tender acceptance criteria are labeled as conceptual, retrospective or illustrative.
- Three Product Lab exercises address ERP approval, impact-versus-effort prioritization and an API product brief. All use explicitly fictional scenarios and proposed measures.
- Serif display typography, warm neutrals, dark slate evidence panels and copper accents. System light and dark palettes share a responsive layout. Browser-native links, diagrams and tables retain functionality without scripts.
- The academic section distinguishes the [TinyML graduation project](https://github.com/alirezanobakht2004/Adaptive-Edge-Cloud-TinyML) from the IEEE conference paper. The paper’s authors, title, venue and date were checked in [publisher-deposited Crossref metadata](https://api.crossref.org/works/10.1109/IBAAIDS66771.2026.11567393).
- The canonical resume uses two A4 pages, with work history first and project evidence, skills, education and research second. HTML, extracted text and a selectable PDF are provided.
- Shared data resides in _content/portfolio.json. Site generation uses _tools/build_site.py, _tools/site_shared.py and _tools/editorial.py. _tools/build_resume.py exports and verifies the PDF and text. The site has no new production dependencies.
- Public routes preserve the four case-study URLs, the current resume URL and old HTML redirects. Canonicals, JSON-LD, sitemap, robots and the 1200 × 630 portrait-based sharing image were updated or checked.

## Refinement passes

| Pass | Change |
| --- | --- |
| Strategy and evidence | Reviewed earlier career evidence and recovered the two academic sources. Preserved chronology and actual role titles. Used qualitative outcomes where earlier benchmarks had no supporting method. |
| Art direction and interaction | Built light and dark reading palettes, an editorial hierarchy and accessible workflow artifacts. Moved scope, evidence and resume actions into distinct navigation paths. |
| Review and validation | Reviewed the result through recruiter, product, engineering, design, resume and technical lenses. Improved Work’s flagship presentation and role metadata. Added acceptance behavior and measurements to cases. Enlarged resume typography and spacing after inspecting both pages. Re-ran browser, accessibility and export checks. These review lenses were applied by the implementer. |

## Measured verification

| Check | Result |
| --- | --- |
| Static | 14 public routes checked for local assets, fragment targets, canonicals, schema, sitemap, shared content constraints and the unified resume. Generated content matched. |
| Responsive | 13 employer-facing routes at 320, 375, 390, 430, 768, 1024, 1280, 1440 and 1920 px in Chrome. No horizontal overflow. Browser captures at mobile, tablet and desktop sizes are outside the checkout. |
| Journeys | Experience to resume, PDF and contact; Work to case artifact and next project; Product Lab to exercise and next exercise; keyboard skip-link focus and legacy resume redirects passed. |
| Accessibility | axe found no violations in 26 mobile scans across both schemes and in 26 additional WCAG-tagged scans at mobile and desktop widths. This is automated evidence. |
| Resume | Two A4 pages inspected after rendering. Verified selectable text, heading order, engineering keywords, seven external link annotations and an exact match between the text export and extracted text. |
| Performance | Final local Chrome Lighthouse mobile simulation reported 100 for Performance, Accessibility, Best Practices and SEO. LCP 0.75 s, CLS 0, TBT 0 ms. Captured baseline LCP was 1.50 s. These are local lab results; INP and production field data were unavailable. |

## Limits and maintenance

A standalone Top Tec ERP case and historical numerical impact claims need stronger source artifacts. The private evidence matrix and screenshots are outside the public checkout. Real-device and independent assistive-technology testing were not performed. DOCX was not produced because a reliable local Word-layout rendering pipeline was unavailable. V3 was not pushed or deployed.

Follow the [maintenance instructions](../README.md#update-content-and-generate) to update experience, add cases and exercises, and regenerate the website, resume and validation results.
