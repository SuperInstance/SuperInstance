#!/usr/bin/env python3
"""Every install command in our docs must name a package that exists and is ours.

    python3 scripts/check_installs.py            # against scripts/packages.json, no network
    python3 scripts/check_installs.py --online   # also asks the registries whether packages.json is still true

A name that nobody owns is as bad as a stranger's: anyone can register it, and our readers would run it.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOWN = json.loads((ROOT / "scripts/packages.json").read_text())
SUFFIXES = {".md", ".html", ".sh", ".yml", ".txt"}
# Dated records of what was said at the time. They may mention a name nobody owns, never a stranger's.
HISTORY = re.compile(r"^(reviews/|docs/archive/|docs/SESSION-|docs/essays/SHIPPING-LOG)")

FLAGS = r"((?:[ \t]+-{1,2}[A-Za-z][\w-]*(?:=\S+)?)*)"
NAME = r"(@?[A-Za-z][\w.-]*(?:/[\w.-]+)?)"
COMMANDS = {
    "cargo": re.compile(rf"\bcargo\s+(?:install|add){FLAGS}[ \t]+{NAME}((?:[ \t]+{NAME})*)"),
    "npm": re.compile(rf"\b(?:npm\s+(?:install|i|create)|npx|pnpm\s+add|yarn\s+add){FLAGS}[ \t]+{NAME}((?:[ \t]+{NAME})*)"),
    "pip": re.compile(rf"\bpip3?\s+install{FLAGS}[ \t]+[\"']?{NAME}((?:[ \t]+{NAME})*)"),
}
ELSEWHERE = re.compile(r"--(git|path)\b|(^|\s)-(e|r)\b")
WORDS = {"X", "command", "or", "for", "and", "is", "in", "the", "to", "if", "install", "installs"}


def commands(text: str):
    """(position, registry, package) for each package an install command names."""
    for registry, pattern in COMMANDS.items():
        for m in pattern.finditer(text):
            if (ELSEWHERE.search(m[1]) or text.startswith("+", m.end(2))):
                continue
            # Only npm and pip take several names on one line, and prose may follow the first.
            rest = m[3].split() if registry != "cargo" else []
            names = [m[2]] + [n for n in rest if n in KNOWN["strangers"][registry] or n.startswith("@")]
            for name in names:
                name = name.rstrip(".")
                if registry == "npm" and "/" in name and not name.startswith("@"):
                    continue  # npm install owner/repo: straight from GitHub
                if registry == "npm" and name != name.lower():
                    continue  # npm names are lower case, so this is prose
                if name not in WORDS and not name.endswith("-"):
                    yield m.start(), registry, name


def problem(registry: str, name: str, history: bool = False) -> str | None:
    if name in KNOWN["strangers"][registry]:
        return KNOWN["strangers"][registry][name]
    if history or name in KNOWN["ours"][registry] or name in KNOWN["tools"][registry]:
        return None
    return "not in scripts/packages.json: is it published, and is it ours?"


def scrub(text: str) -> str:
    """For the generated catalog, which quotes repository descriptions: drop install commands that would mislead."""
    for start, registry, name in sorted(commands(text), reverse=True):
        if problem(registry, name):
            end = text.index(name, start) + len(name)
            text = text[:start].rstrip(" .—-⛵") + text[end:]
    return text


def check_docs() -> list[str]:
    found = []
    for path in subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines():
        if Path(path).suffix not in SUFFIXES:
            continue
        text = (ROOT / path).read_text(errors="replace")
        for start, registry, name in commands(text):
            if why := problem(registry, name, bool(HISTORY.match(path))):
                found.append(f"{path}:{text.count(chr(10), 0, start) + 1}: {registry} package `{name}`: {why}")
    return found


URLS = {"cargo": "https://crates.io/api/v1/crates/{}", "npm": "https://registry.npmjs.org/{}", "pip": "https://pypi.org/pypi/{}/json"}


def check_registries() -> list[str]:
    found = []
    for registry, names in KNOWN["ours"].items():
        for name in names:
            request = urllib.request.Request(URLS[registry].format(name.replace("/", "%2f")), headers={"User-Agent": "SuperInstance check_installs"})
            try:
                data = json.load(urllib.request.urlopen(request, timeout=30))
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    found.append(f"{registry} package `{name}` does not exist")
                    continue
                raise
            info = data.get("crate") or data.get("info") or data
            links = " ".join(map(str, [info.get("repository"), info.get("homepage"), info.get("home_page"), info.get("project_urls")]))
            if "github.com" in links and "github.com/superinstance/" not in links.lower():
                found.append(f"{registry} package `{name}` links to somebody else: {links}")
            elif "github.com" not in links:
                print(f"note: {registry} package `{name}` links to no repository, so nobody can tell that it is ours")
    return found


if __name__ == "__main__":
    problems = check_docs() + (check_registries() if "--online" in sys.argv else [])
    print("\n".join(problems) or "Every install command names a package of ours.")
    sys.exit(bool(problems))
