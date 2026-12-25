"""Offline regressions for the public preview links."""
import json
import unittest
from pathlib import Path
from unittest.mock import Mock

from check_profile import API, GITHUB, PROTOCOL, SITE, check

README = Path("README.md").read_text(encoding="utf-8")


def response(url):
    if url.startswith(SITE):
        return '<main id="lab"></main><aside id="lora"></aside><video id="film"></video>'
    if "/contents/" in url:
        return json.dumps({"type": "file", "html_url": GITHUB + PROTOCOL})
    return json.dumps({"private": False, "full_name": "chen-Quantum/" + url.removeprefix(API)})


class ProfileTest(unittest.TestCase):
    def test_public_links(self):
        check(README, response)

    def test_missing_section_on_one_page(self):
        def missing(url):
            if url == SITE + "projects/second-cut/":
                return '<main id="other"></main>'
            return response(url)

        with self.assertRaisesRegex(ValueError, "second-cut/#lab"):
            check(README, missing)

    def test_missing_film_link(self):
        with self.assertRaisesRegex(ValueError, "Missing project"):
            check(README.replace("shuffle-scope/#film", "shuffle-scope/"), response)

    def test_wrong_demo(self):
        with self.assertRaisesRegex(ValueError, "wrong project"):
            check(README.replace("second-cut-demo", "shuffle-scope-demo"), response)

    def test_visibility_change(self):
        def hidden(url):
            if url == API + "crisp-memory-demo":
                return json.dumps({"private": True})
            return response(url)

        with self.assertRaisesRegex(ValueError, "public repository"):
            check(README, hidden)

    def test_unlisted_repo_is_never_requested(self):
        get = Mock()
        with self.assertRaisesRegex(ValueError, "Unlisted"):
            check(README + f"\n\n[Extra]({GITHUB}unlisted-example)", get)
        get.assert_not_called()
