# Portfolio V9 implementation report

V9 presents one Technical Product Manager profile across software products and industries. The homepage, professional summary, structured data and social preview lead with product strategy, Agile delivery and active .NET and Java engineering. Industry experience remains visible where it provides context for specific work.

## Portfolio and professional experience

- [Home](../index.html) introduces discovery, requirements, delivery and measurement. The first screen includes shortcuts to Jira and Scrum, engineering stacks and selected decisions. The experience section preserves the actual Top Tec and Hiromap titles.
- [Selected decisions](../work/index.html#decisions) gives equal space to four examples. Hiro shows API authorization and dashboard behavior. Tender shows testable lifecycle rules. Reservations shows a shared model across three modes. Offline Survey shows validation and recovery under unreliable connectivity. Case comparisons are identified as retrospective.
- [Experience](../experience.html) describes requirements and process boundaries at Top Tec, and API contracts, permissions, dashboard integration, Java services and recovery behavior at Hiromap. The descriptions draw on the original engineering and product resumes, the existing case studies and prior portfolio revisions.
- [Competencies](../competencies.html) retains all 20 domains and eight pillars. The [playbook](../approach.html) shows how Jira, Scrum, Lean and Kanban support work from planning through release. It compares prioritization methods and presents three proposed metric designs for onboarding, workflow and API products.
- [Workbench](../lab/index.html) introduces [Design Handoff Hub](../lab/design-handoff.html) as an independent concept. It explains how to trace Figma states, Jira acceptance criteria and API contracts, with explicit loading, permission, validation and error handling. The fictional approval pilot remains available as a worked example.
- [Engineering](../engineering.html) preserves direct .NET and Java paths and makes project, architecture, data, testing and integration evidence easy to find.

## Unified resume

The summary is domain-neutral and places Jira, Scrum, both stacks and measurable outcomes on the first page. The role entries come before five product and business groups. Page two leads with engineering, followed by four concise project entries, additional experience, education and research. Design Handoff Hub is described in the resume as a concept. Its case link is on the local portfolio and will be public when V9 is released.

The refined Executive Editorial layout uses a serif masthead, a teal and navy rule, selectable text, one reading column and more line spacing on page two. The V8 three-design exploration informed the retained visual direction. Both new A4 pages were rendered and reviewed in color and grayscale. The populated body occupies approximately 83% and 75% of the respective page heights, excluding the folios.

The [HTML](../assets/resumes/alireza-nobakht-technical-product-resume.html), [PDF](../assets/resumes/alireza-nobakht-technical-product-resume.pdf) and [plain-text](../assets/resumes/alireza-nobakht-technical-product-resume.txt) representations match in text and reading order. The PDF contains seven embedded font resources and 10 matching link destinations. Verification used extraction and order checks. Employer ATS ingestion was outside the tested scope.

## Validation

| Check | Observed result |
| --- | --- |
| Static site | 23 canonical or error routes passed canonical, structured data, sitemap, link, asset and resume checks. Both legacy resume URLs redirected to the same TPM resume in Chromium. |
| Responsive browser | 138 runs across six widths from 320 to 1920 px. No horizontal overflow, console errors or failed requests in the capture. Full-height screenshots were captured for every route at each width, including supplemental captures of the long ERP exercise. |
| Text enlargement | 46 runs at 200% root text size at 320 and 390 px. No horizontal overflow or clipped visible text reported by the geometry probe. At 390 × 844, the shortcut to the selected decisions sits at y=581–613. |
| Accessibility | 92 axe scans across 23 routes at 390 and 1440 px in light and dark. No reported violations. Manual browser actions covered keyboard focus, the skip link and all 20 disclosures. |
| Interactions | 33 test groups covered mobile navigation, the four decision links, stack routes, Jira, the design exercise, analytics and real downloads. The homepage and resume PDF downloads matched the canonical file byte for byte. |
| Performance | Lighthouse’s local mobile profile scored 100/100/100/100 for performance, accessibility, best practices and SEO on Home, Competencies and the HTML resume. Observed LCP was about 901 ms, 901 ms and 751 ms respectively, with zero CLS in each run. These are local readings. |
| Packaging | The site staged successfully for GitHub Pages in a local scratch directory. The V9 checkout and artifacts were kept local. |

LinkedIn restricted the automated external check. The scholarly DOI resolved to the publisher, which returned HTTP 202 to the automated session. GitHub Pages production deployment and the custom missing-page response are outside the local validation.

## Reproduce

Run the site and resume commands in the [README](../README.md#update-content-and-generate). The private V9 validation bundle contains Chromium fixtures and screenshots. The browser runs use the Puppeteer Core 25.19.0, axe-core 4.14.1 and Lighthouse 13.6.0 scratch dependencies documented in the [V8 report](portfolio-v8-report.md#reproduce). Set `V8_SITE` to the local URL for the shared inventory, capture, link and Lighthouse scripts. Run the V9 interaction and text-resize scripts from the portfolio checkout so the interaction test can verify the PDF against the canonical source file.

~~~powershell
$env:V8_SITE = 'http://127.0.0.1:8000/'
node "$V8/chromium-regression.cjs" "$SCRATCH" "$V9" inventory
node "$V8/chromium-regression.cjs" "$SCRATCH" "$V9" capture
node "$V8/chromium-regression.cjs" "$SCRATCH" "$V9" links
node "$V8/performance.cjs" "$SCRATCH" "$V9" performance
node "$V9/text-resize-regression.cjs" "$SCRATCH" "$V9" $env:V8_SITE v9
node "$V9/interaction-regression.cjs" "$SCRATCH" "$V9" $env:V8_SITE
~~~
