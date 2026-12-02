"""Check generated public routes, assets, fragments, metadata and resume references."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import json
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

from build_site import BASE, PAGES, RESUME, ROOT


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
        self.downloads = []
        self.canonicals = []
        self.images = []
        self.headings = 0

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "h1":
            self.headings += 1
        if tag == "img":
            assert attrs.get("alt") is not None, "Image lacks alt text"
            self.images.append(attrs["src"])
        if tag in ("link", "a") and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs["href"])
        if tag == "a" and "download" in attrs:
            self.downloads.append(attrs["href"])


def target(source, href):
    url = urlsplit(href)
    if url.scheme or url.netloc:
        return None, ""
    if not url.path:
        return source, unquote(url.fragment)
    path = unquote(url.path)
    dest = ROOT / path.lstrip("/") if path.startswith("/") else source.parent / path
    dest = dest.resolve()
    assert dest == ROOT or ROOT in dest.parents, (source, href)
    if dest.is_dir():
        dest /= "index.html"
    return dest, unquote(url.fragment)


def main():
    pages = {}
    routes = [page or "index.html" for page in PAGES] + ["404.html"]
    listed = ElementTree.parse(ROOT / "sitemap.xml").getroot()
    assert [item[0].text for item in listed] == [BASE + page for page in PAGES]
    assert BASE + "sitemap.xml" in (ROOT / "robots.txt").read_text(encoding="utf-8")
    for route in routes:
        path = ROOT / route
        source = path.read_text(encoding="utf-8")
        page = Page()
        page.feed(source)
        assert page.headings == 1, route
        assert max(Counter(page.ids).values(), default=0) <= 1, route
        expected = BASE if route == "index.html" else BASE + route
        assert page.canonicals == [expected], route
        schema = source.split('<script type="application/ld+json">', 1)[1].split("</script>", 1)[0]
        assert json.loads(schema)["@graph"][0]["@type"] == "Person", route
        pages[path] = page

    downloads = set()
    for path, page in pages.items():
        for href in page.links + page.images:
            dest, fragment = target(path, href)
            if dest is not None:
                assert dest.is_file(), (path, href)
                if fragment and dest in pages:
                    assert fragment in pages[dest].ids, (path, href)
        for href in page.downloads:
            downloads.add(target(path, href)[0])
    assert downloads == {ROOT / (RESUME + ".pdf")}
    assert (ROOT / "assets/images/social-preview.png").is_file()
    for name in ("dotnet-backend", "java-spring-boot-backend"):
        old = ROOT / f"assets/resumes/alireza-nobakht-{name}-resume"
        assert not old.with_suffix(".pdf").exists()
        alias = old.with_suffix(".html").read_text(encoding="utf-8")
        assert 'name="robots" content="noindex"' in alias
        assert f"url={Path(RESUME).name}.html" in alias
    print(f"Checked {len(routes)} routes, canonical URLs, schema, sitemap, assets, legacy redirects and unified PDF.")


if __name__ == "__main__":
    main()
