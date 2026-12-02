# Alireza Nobakht · Technical Product Portfolio

Technical product management portfolio backed by hands-on .NET and Java engineering.

- [Home](index.html), [Work](work/index.html), [Experience](experience.html), [Product Lab](lab/index.html), [About](about.html)
- [Resume HTML](assets/resumes/alireza-nobakht-technical-product-resume.html), [PDF](assets/resumes/alireza-nobakht-technical-product-resume.pdf), [plain text](assets/resumes/alireza-nobakht-technical-product-resume.txt)
- [V3 implementation and validation](docs/portfolio-v3-report.md)

## Update content and generate

1. Edit [_content/portfolio.json](_content/portfolio.json). Experience records share titles, employers and dates, with separate website copy and resume bullets.
2. Add projects with a unique ID, route and classification. Include the operating context, individual contribution, artifact and outcome. Label retrospective comparisons and proposed measures.
3. Add Product Lab exercises to the lab collection with explicit assumptions, decisions, acceptance criteria or measurement plans. Link capabilities to supporting work.
4. Add academic records with public primary sources. Keep internal evidence and employer materials outside this public checkout.
5. Use Python 3.12 or newer. Resume export also needs Chrome, Chromium or Edge and the development dependency pypdf. Use --chrome PATH if the executable is not auto-detected.

~~~sh
python -B _tools/build_site.py
python -B _tools/build_resume.py
python -B _tools/build_site.py --check
python -B _tools/check_site.py
python -B _tools/build_resume.py --check
git diff --check
python -m http.server 8000 --bind 127.0.0.1
~~~

Open [local preview](http://127.0.0.1:8000/). Inspect the rendered A4 pages after export. To refresh the social preview, render [_tools/social-preview.html](_tools/social-preview.html) at 1200 × 630 in Chrome and replace the PNG.

GitHub Pages publishes the generated HTML with the existing configuration. The public frontend has no runtime JavaScript or frontend build dependencies. It uses the system color scheme. Historical HTML resume URLs forward to the unified resume.
