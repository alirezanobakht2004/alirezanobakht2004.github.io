# Portfolio V7 implementation report

## Verified baseline

Seven cache-busted V6 routes matched the checkout before changes, including the HTML, text and PDF resume. The live PDF had two pages and the V6 headline. The audit confirmed that Jira was missing from the resume while Scrum was visible lower in the product skills. Chrome captured the published V6 at mobile, tablet and desktop widths.

## Four refinement passes

| Perspective | Issue addressed | Revision inspected |
| --- | --- | --- |
| Head of Product | The previous portfolio made methods easier to find than decisions and decision thresholds. | Added four decision records with alternatives, criteria, risks, signals and reconsideration points. Separated pilot KPIs into product, commercial, adoption, delivery and reliability measures. |
| Agile Product Operations | Sprint, issue hierarchy and release readiness were scattered through the material. | Added a linked operating model and a fictional 15-item Jira backlog with CSV export. Clarified who maintains the Sprint Backlog, how refinement works and how UAT differs from the Definition of Done. |
| Technical recruiter | Product emphasis could obscure hands-on stack and workflow credibility. | Kept .NET and Java on page one, preserved actual titles and scoped Top Tec descriptions, and tied Hiromap APIs and offline Java work to operational constraints. |
| Resume design | V6 used conventional print styling. | Rendered Executive Editorial, Modern Technical Product and Premium Swiss Minimalism from the same content. Selected Executive Editorial for its clearer role hierarchy and restrained print treatment. Increased body type to 10.9 pt after the comparison and verified both printed pages again. |

## Content and artifacts

- The homepage leads with Technical Product Manager. Scrum, Jira, the roadmap, KPIs and both engineering stacks are visible early.
- Competencies retains all eight pillars and 20 domains. Internal evidence classifications live outside the tracked portfolio.
- Agile Delivery & Product Operations connects the Product Goal, backlog, Jira, acceptance, the Increment, release and outcome feedback. Scrum terms were checked against the [official Scrum Guide](https://scrumguides.org/scrum-guide.html).
- The Workbench leads with six linked ERP artifacts. The CSV uses numeric IDs and parent rows and follows the [Atlassian importer field guidance](https://support.atlassian.com/jira-cloud-administration/docs/import-data-from-a-csv-file/). The portfolio does not claim a Jira import was performed.
- The product decision showcase pairs retrospective engineering cases with explicitly identified illustrative decisions. The underlying ERP, API and AI artifacts are drafts for review.

## Validation

| Check | Result |
| --- | --- |
| Generated site | 22 HTML routes including 404 checked for canonical metadata, structured data, headings, links, fragments, downloads and legacy resume aliases. |
| Browser | 21 routes tested at nine widths between 320 and 1920 px and at 844 × 390 in landscape. Checked the product and engineering paths, the Scrum model, decision links, CSV response, PDF response, keyboard skip link and disclosures. No horizontal overflow or uncaught runtime errors in the run. |
| Accessibility | Zero axe violations across 42 mobile light/dark scans and 42 additional tagged mobile/desktop scans. Visual review and keyboard checks covered key routes. |
| Performance | Local Lighthouse mobile simulation scored 100 in all four categories. LCP 0.902 seconds, CLS 0 and TBT 0 ms. |
| Resume | Two A4 pages rendered and inspected in color and grayscale. Full ordered source, HTML, PDF and text parity. Ten exact hyperlink targets and eight embedded PDF font resources verified. Jira, Scrum, Product Backlog, KPIs, OKRs and both stacks checked on page one. |
| Published parity regression | `--check-live` rejected the earlier V6 HTML, PDF and text when checked against the validated V7 files. This is expected because V7 is local. |
| Backlog | Read and validated 15 CSV rows, including acceptance criteria, numeric parent IDs, priorities, estimates and release mapping. No live Jira import or employer connection. |
| External links | The Scrum Guide, Atlassian import reference and GitHub profile responded. The DOI resolved to IEEE. LinkedIn returned HTTP 999 to the automated link check. |

## Maintenance and evidence limits

Run the [maintenance commands](../README.md#update-content-and-generate) after source changes. The Pages workflow keeps the local generated-file and resume checks before packaging. Use `--check-live` after an authorized deployment to compare the public downloads.

Practical Scrum and Jira experience is owner-confirmed. Jira edition, exact employer-level activities, historical metrics, formal Product Owner duties and administrative access remain open. Private hiring requirements, experience confirmations, visual explorations and browser captures are outside the repository. V7 has not been pushed or deployed.
