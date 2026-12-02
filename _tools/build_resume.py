"""Generate and verify the canonical A4 resume with a Chromium browser."""
from argparse import ArgumentParser
import os
from pathlib import Path
from shutil import which
from subprocess import run
from tempfile import TemporaryDirectory

from build_site import DATA, RESUME, ROOT, resume

SECTIONS = (
    "Alireza Nobakht", "Core Competencies", "Professional Experience",
    "Selected Projects", "Product & Technical Skills", "Education", "Research and Publication",
)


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


def verify(path):
    try:
        from pypdf import PdfReader
    except ImportError as error:
        raise SystemExit("Install the development dependency pypdf before exporting.") from error

    reader = PdfReader(path)
    if not 1 <= len(reader.pages) <= 2:
        raise ValueError("Resume must have one or two pages.")
    pages = []
    links = set()
    for page in reader.pages:
        width, height = map(float, (page.mediabox.width, page.mediabox.height))
        if abs(width - 595.28) > 1 or abs(height - 841.89) > 1:
            raise ValueError("Resume pages must be A4.")
        text = page.extract_text().strip()
        if len(text) < 250:
            raise ValueError("Unexpected blank or nearly blank resume page.")
        pages.append(text)
        for ref in page.get("/Annots", []):
            action = ref.get_object().get("/A", {})
            if uri := action.get("/URI"):
                links.add(str(uri))
    text = "\n\n".join(pages) + "\n"
    heading_lines = [line.strip() for line in text.splitlines()]
    positions = [heading_lines.index(section) for section in SECTIONS]
    if positions != sorted(positions):
        raise ValueError("Unexpected resume reading order.")
    if any(stack not in text for stack in ("Java/Spring Boot", "C#/.NET")):
        raise ValueError("Missing engineering foundation.")
    normalized = " ".join(text.split())
    if any(label not in normalized for label, _ in DATA["resumeCompetencies"]):
        raise ValueError("Missing product competency group.")
    if len(links) < 7 or any(not link.startswith(("https://", "mailto:")) for link in links):
        raise ValueError("Missing or invalid external links in the resume.")
    return text, len(pages), len(links)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--chrome", default=find_chrome(), help="Path to Chromium, Chrome or Edge.")
    parser.add_argument("--check", action="store_true", help="Verify the existing PDF and text export.")
    args = parser.parse_args()
    stem = ROOT / RESUME
    html, pdf, plain = (stem.with_suffix(ext) for ext in (".html", ".pdf", ".txt"))
    if args.check:
        text, pages, links = verify(pdf)
        if plain.read_text(encoding="utf-8") != text:
            parser.exit(1, "The text export is stale.\n")
    else:
        if not args.chrome:
            parser.error("Provide the browser executable with --chrome.")
        html.write_text(resume().rstrip() + "\n", encoding="utf-8", newline="\n")
        with TemporaryDirectory(prefix="portfolio-resume-") as work:
            output = Path(work) / "resume.pdf"
            run([
                args.chrome, "--headless=new", "--no-first-run", "--disable-background-networking",
                "--no-pdf-header-footer", f"--user-data-dir={Path(work) / 'profile'}",
                f"--print-to-pdf={output}", html.as_uri(),
            ], check=True, timeout=40)
            if not output.is_file():
                parser.exit(1, "Browser did not produce a PDF.\n")
            text, pages, links = verify(output)
            pdf.write_bytes(output.read_bytes())
            plain.write_text(text, encoding="utf-8", newline="\n")
    print(f"Verified resume: {pages} A4 page(s), readable section order, {links} external links.")


if __name__ == "__main__":
    main()
