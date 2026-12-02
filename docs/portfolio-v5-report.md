# Portfolio V5 implementation report

## Scope

V5 uses one public identity, **Technical Product Manager**. The employer history retains the documented job titles and dates. The portfolio connects product decisions to work in EPC ERP, operational software, software integrations and connected field systems. C#/.NET and Java/Spring Boot have independent engineering evidence and equal prominence in the homepage and resume.

The GitHub Pages baseline was V4 at commit `05e62267abb`. The live homepage, Experience, Competencies, Workbench route and resume PDF matched that checkout after normalizing HTML line endings. The before captures were taken in Chrome before editing. V5 is prepared in the local checkout.

## Five refinement passes

| Pass | Changes |
| --- | --- |
| Positioning | Established the single TPM headline and shortened the opening pitch. The primary actions go to the unified resume, supported product contributions and the capability map. |
| Experience | Compared the case records and archived resumes. Expanded Top Tec EPC ERP scope and Hiromap’s operational, field, geospatial and device work. Kept engineering tenure, employment titles and established dates consistent. |
| Competencies | Built a machine-readable eight-pillar, 20-domain map. Added 12 linked lifecycle stages and nine Workbench collections. Each competency describes application and methods and links to a deliverable, case or clearly labeled draft. |
| Design and UX | Refined the light and dark palettes, portrait presentation, project flow figures and two-stack engineering feature. Visual review identified dense tables at 320 px. Mobile rows now display stacked cells with their context while retaining table roles and headers. Updated the favicon and social image. |
| Resume and employer review | Benchmarked ERP, API, platform and AI postings. Expanded relevant role bullets and linked selected projects. Adjusted print spacing after the first export moved a short role to an extra page. Verified the two-page export and created private coverage, role benchmark, confirmation and interview notes. |

## Portfolio changes

- The [competency page](../competencies.html) covers all owner-confirmed domains and distinguishes historical work, independent projects, academic work and case drafts.
- The [product approach](../approach.html) defines decisions, outputs and evidence from strategy to improvement.
- The [Product Workbench](../lab/index.html) includes a fictional ERP pilot with workflow research, transition rules, requirements, RICE inputs, readiness gates, measurement, option economics and adoption planning. The partner API and AI evaluation briefs make constraints, alternatives and failure handling visible.
- The [work index](../work/index.html) leads to the ERP experience and evidence from Hiro, Offline Survey, Tender, Reservations, Geospatial, LedgerFlow, Connected Systems and TinyML. Cases link to related capability domains.
- The [unified resume](../assets/resumes/alireza-nobakht-technical-product-resume.html) is editable through the same portfolio data as the site. Its two A4 pages include four Top Tec bullets, five Hiromap bullets, eight competency groupings, two stack summaries, selected projects, education and research.

## Validation

| Check | Measured result |
| --- | --- |
| Static build | 21 HTML routes, including the 404 page, checked for one H1, canonical metadata, JSON-LD, fragment links, assets, sitemap, download targets and old HTML resume redirects. Generated files match their sources. |
| Browser layouts | Chrome checked 20 user-facing routes at 320, 375, 390, 430, 768, 1024, 1280, 1440 and 1920 px and at 844 × 390 landscape. No horizontal overflow or uncaught browser runtime errors in the tested routes. |
| Recruiter and evidence journeys | Tested homepage to Experience and resume, PDF response, Work to Hiro and a related case, Workbench to ERP and AI, artifact download, competency anchor navigation, keyboard skip and disclosure, and legacy resume links. |
| Accessibility | Zero axe violations in 40 mobile scans across both system themes and zero in 40 tagged WCAG scans across desktop and mobile. Chrome used reduced-motion emulation for the theme scans. This is automated evidence and targeted keyboard testing. |
| Lighthouse | Local mobile simulation on the homepage scored 100 for Performance, Accessibility, Best Practices and SEO. LCP rounded to 0.90 seconds, CLS 0 and TBT 0 ms. These measurements are from a local test. |
| Resume | Two rendered A4 pages visually inspected. Extracted text matches the plain-text export and preserves section order. Both stacks, all eight groups and 10 external PDF link destinations verified. |
| Outside links | The GitHub profile and repositories responded. The IEEE DOI resolved to the publisher record and Crossref confirmed its metadata. LinkedIn returned HTTP 999 to the scripted check and could not be verified automatically. |

## Maintenance and limits

Use the [maintenance commands](../README.md#update-content-and-generate) to regenerate the site and the single resume. Browser screenshots, the domain audit and interview notes are outside the public repository. A Word format was deferred because a reliable Word-layout validation path was unavailable.

Current evidence does not establish specific employer roadmap ownership, formal commercial accountability or quantified release outcomes. The private checklist records the author confirmations needed to publish detailed examples. The Workbench exercises remain fictional drafts for owner review.
