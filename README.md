# Alireza Nobakht · Technical Product Manager | Software Engineer

One product and software engineering portfolio, with enterprise workflow evidence and hands-on .NET and Java work.

- [Home](index.html) · [Work](work/index.html) · [Competencies](competencies.html) · [Engineering](engineering.html) · [Experience](experience.html)
- [Product playbook](approach.html) · [Product Workbench](lab/index.html) · [About](about.html)
- [Resume HTML](assets/resumes/alireza-nobakht-technical-product-resume.html) · [PDF](assets/resumes/alireza-nobakht-technical-product-resume.pdf) · [plain text](assets/resumes/alireza-nobakht-technical-product-resume.txt)
- [V6 implementation report](docs/portfolio-v6-report.md)

## Update content and generate

1. Edit [_content/portfolio.json](_content/portfolio.json) for the profile, dates, resume, professional cases and publications.
2. Edit [_content/capabilities.json](_content/capabilities.json) for the eight pillars, 20 domains and 12-stage playbook. Keep each capability connected to an appropriate example and its resume group.
3. Edit [_content/product.json](_content/product.json) for engineering cases and the ERP Workbench proposal. Keep private evidence outside the checkout. Review conceptual drafts before presenting them as personal work.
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

Open [local preview](http://127.0.0.1:8000/). Check both rendered A4 pages after exporting the resume. Regenerate the social image from [_tools/social-preview.html](_tools/social-preview.html) at 1200 × 630 whenever its portrait, copy or colors change.

GitHub Pages uses the [validation and publishing workflow](.github/workflows/portfolio-pages.yml). It checks generated output and compares the text and destinations of all resume hyperlinks against the source before uploading the public package. A stale PDF, HTML or text export fails validation and blocks the deployment job. The site uses system light and dark themes and has no runtime JavaScript or frontend build dependency. Historical HTML resume links remain available.
