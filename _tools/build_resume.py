"""Generate and verify the canonical A4 resume with a Chromium browser."""
from argparse import ArgumentParser
from html.parser import HTMLParser
import os
from pathlib import Path
import re
from shutil import which
from subprocess import run
from tempfile import TemporaryDirectory
from time import time_ns
from unicodedata import normalize
from urllib.parse import urljoin
from urllib.request import Request, urlopen

from build_site import BASE, RESUME, ROOT, resume


class ResumeContent(HTMLParser):
    """Read visible resume content and its link targets in document order."""

    def __init__(self, html):
        super().__init__()
        self.in_resume = False
        self.text = []
        self.links = set()
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.in_resume = True
        if self.in_resume and tag == "a":
            self.links.add(dict(attrs)["href"])

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_resume = False

    def handle_data(self, data):
        if self.in_resume:
            self.text.append(data)


def normalized_text(text):
    # Chromium adds list bullets and wraps text across physical lines and pages.
    return re.sub(r"[\s•\u00ad]+", "", normalize("NFKC", text))


def check_text_parity(actual, expected):
    actual = normalized_text(actual)
    expected = normalized_text(expected)
    if actual == expected:
        return
    mismatch = next((index for index, (a, b) in enumerate(zip(actual, expected)) if a != b), min(len(actual), len(expected)))
    start, stop = max(0, mismatch - 26), mismatch + 65
    raise ValueError(f"PDF content differs from the canonical HTML near character {mismatch}.\n"
                     f"Expected {expected[start:stop]!r}\nFound    {actual[start:stop]!r}")


def find_chrome():
    for name in ("chrome", "chromium", "google-chrome", "msedge"):
        if executable := which(name):
            return executable
    for folder in (os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)")):
        if folder:
            for relative in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe"):
                candidate = Path(folder) / relative
                if candidate.is_file():
                    return str(candidate)
    return None


def verify(path, source):
    try:
        from pypdf import PdfReader
    except ImportError as error:
        raise SystemExit("Install the development dependency pypdf before exporting.") from error

    reader = PdfReader(path)
    if not 1 <= len(reader.pages) <= 2:
        raise ValueError("Resume must have one or two pages.")
    pages = []
    links = set()
    fonts = set()
    for index, page in enumerate(reader.pages, 1):
        width, height = map(float, (page.mediabox.width, page.mediabox.height))
        if abs(width - 595.28) > 1 or abs(height - 841.89) > 1:
            raise ValueError("Resume pages must be A4.")
        raw = page.extract_text().strip()
        footer = f"Page {index} / {len(reader.pages)}"
        if footer not in raw.splitlines():
            raise ValueError(f"Missing page number {footer!r}.")
        text = "\n".join(line for line in raw.splitlines() if line.strip() != footer).strip()
        if len(text) < 250:
            raise ValueError("Unexpected blank or nearly blank resume page.")
        pages.append(text)
        font_resources = page["/Resources"].get("/Font")
        if not font_resources:
            raise ValueError("PDF page contains no font resources.")
        for reference in font_resources.get_object().values():
            font = reference.get_object()
            face = font.get("/DescendantFonts", [font])[0].get_object()
            descriptor = face.get("/FontDescriptor")
            if descriptor is None or not any(key in descriptor.get_object() for key in ("/FontFile", "/FontFile2", "/FontFile3")):
                raise ValueError(f"Resume font is not embedded: {face.get('/BaseFont')}.")
            fonts.add(str(face.get("/BaseFont")))
        for ref in page.get("/Annots", []):
            action = ref.get_object().get("/A", {})
            if uri := action.get("/URI"):
                links.add(str(uri))
    text = "\n\n".join(pages) + "\n"
    check_text_parity(text, "".join(source.text))
    if links != source.links:
        raise ValueError(f"PDF link parity failed. Missing: {sorted(source.links - links)}. Extra: {sorted(links - source.links)}.")
    required = ("Jira", "Scrum", "Product Backlog", "stakeholder alignment",
                "Requirements engineering", "prioritization", "KPIs", "UX handoff",
                "supplier selection", "correct invalid observations on site", "Independent product simulation",
                "Technical Product Manager", "Backend Engineer", "C#/.NET", "ASP.NET Core",
                "Java", "Spring Boot", "React", "Next.js")
    first_page = normalized_text(pages[0]).casefold()
    missing = [term for term in required if normalized_text(term).casefold() not in first_page]
    if missing:
        raise ValueError(f"Required page-one hiring signals are missing: {', '.join(missing)}.")
    if not fonts:
        raise ValueError("Resume contains no embedded fonts.")
    return text, len(pages), len(links), len(fonts)


def check_live(files):
    stale = []
    probe = time_ns()
    for file in files:
        expected = file.read_bytes()
        path = file.relative_to(ROOT).as_posix()
        url = f"{urljoin(BASE, path)}?resume={probe}"
        request = Request(url, headers={"User-Agent": "Portfolio resume verification", "Cache-Control": "no-cache"})
        with urlopen(request, timeout=12) as response:
            actual = response.read()
        if file.suffix != ".pdf":
            expected, actual = (content.replace(b"\r\n", b"\n") for content in (expected, actual))
        if expected != actual:
            stale.append(path)
    if stale:
        raise ValueError(f"Published resume differs from the validated local files: {', '.join(stale)}.")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--chrome", default=find_chrome(), help="Path to Chromium, Chrome or Edge.")
    parser.add_argument("--check", action="store_true", help="Verify the existing PDF and text export.")
    parser.add_argument("--check-live", action="store_true", help="Verify existing files and compare them with GitHub Pages.")
    args = parser.parse_args()
    stem = ROOT / RESUME
    html, pdf, plain = (stem.with_suffix(ext) for ext in (".html", ".pdf", ".txt"))
    canonical = resume().rstrip() + "\n"
    source = ResumeContent(canonical)
    try:
        if args.check or args.check_live:
            if html.read_text(encoding="utf-8") != canonical:
                raise ValueError("HTML resume is stale. Regenerate it from the portfolio source.")
            text, pages, links, fonts = verify(pdf, source)
            if plain.read_text(encoding="utf-8") != text:
                raise ValueError("The plain-text resume is stale.")
            if args.check_live:
                check_live((html, pdf, plain))
        else:
            if not args.chrome:
                parser.error("Provide the browser executable with --chrome.")
            html.write_text(canonical, encoding="utf-8", newline="\n")
            with TemporaryDirectory(prefix="portfolio-resume-") as work:
                output = Path(work) / "resume.pdf"
                run([
                    args.chrome, "--headless=new", "--no-first-run", "--disable-background-networking",
                    "--no-pdf-header-footer", f"--user-data-dir={Path(work) / 'profile'}",
                    f"--print-to-pdf={output}", html.as_uri(),
                ], check=True, timeout=40)
                text, pages, links, fonts = verify(output, source)
                pdf.write_bytes(output.read_bytes())
                plain.write_text(text, encoding="utf-8", newline="\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Resume validation failed: {error}\n")
    print(f"Verified source, HTML, PDF and text parity: {pages} A4 page(s), {links} exact link targets, {fonts} embedded fonts.")


if __name__ == "__main__":
    main()
