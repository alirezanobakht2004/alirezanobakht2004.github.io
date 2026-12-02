# Portfolio redesign report

## Starting point and positioning

The starting portfolio had a clearer product focus than the original three-track site, but most employer-facing content still lived on a single page. The Hiro route mixed the product story with a large implementation walkthrough. Résumé variants remained available by direct URL, and professional facts were repeated in page markup.

The new portfolio presents engineering experience as evidence for technical product roles. The resume identifies Technical Product Manager and Technical Product Owner as target roles. Employment entries retain the recorded titles, employers, and dates. .NET and Java appear in project and delivery contexts, including ERP, enterprise operations, and offline field software.

## Information architecture and design

- The homepage puts the professional direction, PDF, selected work, and LinkedIn in the first screen. Experience, capabilities, academic background, and contact follow.
- The About page explains the progression from implementation toward requirements, feasibility, and product decisions.
- Four case studies separate the problem, constraints, contribution, decisions, implementation, and outcome. The existing Hiro URL is retained. The other case studies cover offline surveys, procurement, and reservations. Workflow diagrams use accessible HTML.
- The main portfolio uses a neutral dark palette with one green accent, a real portrait, and system typography. The dedicated resume uses a light, single-column print layout.
- The resume is one A4 page with selectable text, standard sections, and five working link annotations. PDF extraction confirmed the intended section order and the presence of the target role, both engineering stacks, employment dates, and education.

## Content and privacy

The three previous resume sources and the portfolio archive were reviewed together. The current public site uses professional email, LinkedIn, GitHub, and city-level location. It publishes the high-level Hiro workflow rather than implementation screenshots. The obsolete Java and .NET PDFs and the old gallery were removed from public paths after checksum-verified archival outside the checkout. The old HTML resume addresses redirect to the current resume, and direct requests for retired PDFs reach the site's friendly 404 on GitHub Pages.

Project claims are limited to scope, specific contributions, and documented outcomes supported by the source material. Figures that lacked a measurement method were omitted from the public copy. A separate local verification report records fact sources, conflicts, and evidence gaps. No publications, awarded certifications, or formal product-management employment were substantiated in the supplied files. Prior Git history was preserved.

## Implementation

| Area | Files |
| --- | --- |
| Shared content | `_content/portfolio.json` |
| Generator and checks | `_tools/build_site.py`, `_tools/check_site.py` |
| Main pages | `index.html`, `about.html`, `hiro-operations-management-platform.html`, `work/`, `404.html` |
| Presentation | `css/portfolio.css`, `css/resume.css` |
| Resume | `assets/resumes/alireza-nobakht-technical-product-resume.html` and its PDF |
| Discovery and publishing | `assets/images/social-preview.png`, `sitemap.xml`, `robots.txt`, `_config.yml` |

Public pages ship HTML and CSS without application JavaScript or new production dependencies. The generator and static checks use the Python standard library. Browser auditing packages were installed in an external temporary directory. The previous styles and scripts associated with the retired layout are in the archived snapshot.

## Validation

| Check | Result |
| --- | --- |
| Static integrity | Eight routes checked for local links, assets, anchor targets, canonical URLs, structured data, sitemap, and unified PDF. Generated files match the content source. |
| Responsive rendering | Seven employer-facing pages checked at 320, 375, 390, 768, 1024, 1280, 1440, and 1920 pixels. No horizontal overflow in Chrome. |
| User journeys | Work, About, experience, resume download, contact link, case-study navigation, keyboard disclosure, and historical resume redirects passed locally. |
| Automated accessibility | axe reported zero violations in 14 scans across the seven routes at mobile and desktop widths. This is an automated result. |
| Visual inspection | Desktop and mobile screenshots and the A4 PDF were inspected. After the first pass, hero spacing was tightened and project links were underlined. The browser checks were then rerun. |
| Search and sharing | Canonicals, Open Graph fields, valid JSON-LD and sitemap, and a 1200 × 630 social image were checked. |
| External links | GitHub profile and LedgerFlow returned HTTP 200. LinkedIn returned HTTP 999 to the automated client, so profile reachability was not verified. |

### Performance

The final local Lighthouse mobile simulation reported **100 performance**, **100 accessibility**, **100 best practices**, and **100 SEO** on the homepage. Largest Contentful Paint was **1.50 seconds**, Cumulative Layout Shift was **0**, and Total Blocking Time was **0 ms**. This was a Chrome lab run against a local test server. There are no production field measurements or reliable INP measurements from this run.

### Remaining limits

Real-device and assistive-technology testing beyond the sampled Chrome widths was not available. The editable deliverables are the HTML and shared JSON. A DOCX could not be reliably validated with the available document renderer. The updated site has not been deployed or pushed.

## Maintenance

Follow the [update and preview steps](../README.md#update-and-preview). Edit data in the shared JSON and presentation in the two CSS files. When changing any case-study or resume content, regenerate the HTML, refresh the A4 PDF, and run both build and route checks. Keep new evidence in the private verification record until it has an agreed public description and, for metrics, a clear measurement method.
