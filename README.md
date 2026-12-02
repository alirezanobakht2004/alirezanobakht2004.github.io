# Alireza Nobakht | Technical Product Portfolio

The portfolio presents one professional direction in technical product management, backed by software engineering experience in .NET and Java.

- [Portfolio](index.html)
- [About](about.html)
- [Hiro case study](hiro-operations-management-platform.html)
- [Current resume](assets/resumes/alireza-nobakht-technical-product-resume.html) and [PDF](assets/resumes/alireza-nobakht-technical-product-resume.pdf)
- [Redesign and maintenance report](docs/portfolio-redesign-report.md)

## Update and preview

1. Edit the shared profile, experience, education, skills, and case study records in [_content/portfolio.json](_content/portfolio.json). Resume bullets and website summaries can differ in length while sharing the same role, employer, and dates.
2. Run `python _tools/build_site.py` to regenerate the public HTML, sitemap, robots file, and social preview source.
3. From the repository root, run `python -m http.server 8000` and open `http://localhost:8000/`. Open the resume, print to A4 at 100% scale with browser headers and footers disabled, and save over the existing PDF. Inspect the printed page before replacing it.
4. If the profile name, role, or portrait changes, render [_tools/social-preview.html](_tools/social-preview.html) at 1200 × 630 in Chrome and replace the existing `assets/images/social-preview.png`.
5. Run `python _tools/build_site.py --check`, `python -B _tools/check_site.py`, and `git diff --check`.

The checked-in HTML runs on GitHub Pages without a frontend build. Jekyll excludes the content source, generator, and documentation through `_config.yml`. The former Java and .NET HTML resume URLs forward to the unified resume. There is one current public PDF. The old PDFs and source materials were archived outside the checkout.

The personal content and portrait are intended for Alireza Nobakht’s professional use.
