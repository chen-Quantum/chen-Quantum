"""Check the profile as a signed-out reader. Run from the repository root."""
import time
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urldefrag
from urllib.request import urlopen

from markdown_it import MarkdownIt

SITE = "https://chengadi.science/"
GITHUB = "https://github.com/chen-Quantum/"
# Each entry describes one public preview and the sections linked from it.
DEMOS = {
    "shuffle-scope": ("shuffle-scope-demo", {"lab", "lora", "film"}),
    "adaptive-stabilizer-readout": ("adaptive-stabilizer-readout-demo", {"lab"}),
    "second-cut": ("second-cut-demo", {"lab"}),
    "crisp-memory-preview": ("crisp-memory-demo", set()),
}
PROTOCOL = "qegk-vision/blob/main/docs/controlled.md"


class Links(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.targets = []
        self.ids = []
        self.meta = {}
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "meta" and "name" in values:
            self.meta[values["name"]] = values.get("content")
        if "id" in values:
            self.ids.append(values["id"])
        if tag in ("a", "img"):
            self.targets.append(values.get("href" if tag == "a" else "src", ""))


def fetch(url):
    for attempt in range(3):
        try:
            with urlopen(url, timeout=15) as response:
                if response.status != 200 or response.url != url:
                    raise ValueError(f"Unexpected response for {url}")
                return response.read().decode("utf-8")
        except (URLError, TimeoutError) as error:
            if attempt == 2 or (isinstance(error, HTTPError) and error.code < 500):
                raise ValueError(f"Could not load {url}: {error}") from error
            time.sleep(2 ** attempt)


def check(readme, get=fetch):
    links = Links(MarkdownIt().render(readme)).targets
    pages = defaultdict(set)
    repos = set()
    previews = {SITE + "projects/" + slug + "/": data for slug, data in DEMOS.items()}
    approved = {repo for repo, _ in DEMOS.values()} | {"qegk-vision"}
    current = None
    for target in links:
        if target.startswith(SITE):
            page, fragment = urldefrag(target)
            pages[page].add(fragment)
            current = previews.get(page)
        elif target.startswith(GITHUB):
            name = target.removeprefix(GITHUB)
            if name == PROTOCOL:
                repos.add("qegk-vision")
                continue
            if name not in approved:
                raise ValueError("Unlisted GitHub destination in the profile")
            if name != "qegk-vision" and (not current or name != current[0]):
                raise ValueError("Demo files linked from the wrong project")
            repos.add(name)
        elif target != "figures/research.svg" or not Path(target).is_file():
            raise ValueError("Unexpected link or missing local image")

    for page, (repo, sections) in previews.items():
        if repo not in repos or not (sections | {""}) <= pages.get(page, set()):
            raise ValueError(f"Missing project or section link for {repo}")

    for page, fragments in pages.items():
        ids = Links(get(page)).ids
        for fragment in fragments - {""}:
            if ids.count(fragment) != 1:
                raise ValueError(f"Missing or duplicate section at {page}#{fragment}")

    # Check the actual GitHub pages without a token or a shared API quota.
    targets = {GITHUB + repo: repo for repo in repos}
    if GITHUB + PROTOCOL in links:
        targets[GITHUB + PROTOCOL] = "qegk-vision"
    for url, repo in sorted(targets.items()):
        meta = Links(get(url)).meta
        if (meta.get("octolytics-dimension-repository_public") != "true"
                or meta.get("octolytics-dimension-repository_nwo") != "chen-Quantum/" + repo):
            raise ValueError(f"Expected a public repository for {url}")

    print(f"Checked {len(set(links))} targets across {len(pages)} pages and {len(repos)} repositories")


if __name__ == "__main__":
    check(Path("README.md").read_text(encoding="utf-8"))
