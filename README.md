# Alireza Nobakht · Technical Product Manager & Backend Developer

One portfolio and resume for Technical Product Manager and Backend Developer roles. Professional case studies connect product decisions about operational workflows to implementations in C#/.NET and Java/Spring Boot.

- [Home](index.html) · [Work](work/index.html) · [Competencies](competencies.html) · [Engineering](engineering.html) · [Experience](experience.html)
- [Product playbook](approach.html) · [Product Workbench](lab/index.html) · [About](about.html)
- [Resume HTML](assets/resumes/alireza-nobakht-technical-product-resume.html) · [PDF](assets/resumes/alireza-nobakht-technical-product-resume.pdf) · [plain text](assets/resumes/alireza-nobakht-technical-product-resume.txt)
- Previous implementation reports [V9](docs/portfolio-v9-report.md) · [V8](docs/portfolio-v8-report.md) · [V7](docs/portfolio-v7-report.md)

## Update content and generate

1. Edit [_content/portfolio.json](_content/portfolio.json) for the profile, dates, resume, professional cases and publications.
2. Edit [_content/capabilities.json](_content/capabilities.json) for the eight pillars, 20 domains and lifecycle. Keep each capability connected to an appropriate example and its resume group.
3. Edit [_content/product.json](_content/product.json) for engineering cases, decision records, the ERP Workbench proposal and its Jira backlog. The same issue records generate the web view and CSV. Keep private evidence outside the checkout and review conceptual drafts before presenting them as personal work.
4. Use Python 3.12 or newer. Resume export needs Chrome, Chromium or Edge and the development dependency `pypdf`. Pass `--chrome PATH` if the executable is not auto-detected.

~~~sh
python -m pip install pypdf==6.21.4
python -B _tools/build_site.py
python -B _tools/build_resume.py
python -B _tools/build_site.py --check
python -B _tools/check_site.py
python -B _tools/build_resume.py --check
git diff --check
python -m http.server 8000 --bind 127.0.0.1
~~~

Open [local preview](http://127.0.0.1:8000/). Review the rendered A4 resume after export. Regenerate the social image from [_tools/social-preview.html](_tools/social-preview.html) at 1200 × 630 whenever its portrait, copy or colors change.

GitHub Pages uses the [validation and publishing workflow](.github/workflows/portfolio-pages.yml). It checks generated files, complete resume text parity, embedded fonts, critical first-page terms and hyperlink destinations before uploading the public package. A stale PDF, HTML or text export fails validation and blocks the deployment job. After an authorized release, run `python -B _tools/build_resume.py --check-live` to compare all three public formats with the validated local files.

The site uses system light and dark themes and has no runtime JavaScript or frontend build dependency. Historical HTML resume links remain available.
