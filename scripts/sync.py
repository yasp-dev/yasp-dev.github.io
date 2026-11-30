#!/usr/bin/env python3
"""Copies yasp's docs and changelog into the site, so the site never has its own copy.

    python3 scripts/sync.py path/to/yasp

The yasp repository's docs/*.md become content/docs/*.md with front matter (title from the
first heading, order and group from ORDER below). Links between docs become Zola links;
links to other files in the repository point at GitHub. CHANGELOG.md becomes
content/changelog.md. Standard library only.
"""

import re
import sys
from pathlib import Path

REPO = "https://github.com/yasp-dev/yasp"

# (file, sidebar group, short title for the sidebar). Docs not listed here still build,
# at the end of "Guides".
ORDER = [
    ("getting-started", "Start here", "Getting started"),
    ("how-it-works", "Start here", "How it works"),
    ("monitors", "Guides", "Monitors"),
    ("probes", "Guides", "Probes and private networks"),
    ("alerts", "Guides", "Alerts from your monitoring"),
    ("status-pages", "Guides", "Status pages"),
    ("incidents", "Guides", "Incidents and maintenance"),
    ("notifications", "Guides", "Notifications and subscribers"),
    ("https", "Guides", "HTTPS and custom domains"),
    ("configuration", "Reference", "Configuration"),
    ("api", "Reference", "API and Terraform"),
    ("operations", "Running yasp", "Operations"),
    ("high-availability", "Running yasp", "High availability"),
    ("observability", "Running yasp", "Metrics and traces"),
    ("saml", "Running yasp", "SAML sign-in"),
    ("scim", "Running yasp", "SCIM provisioning"),
    ("verifying-releases", "Running yasp", "Verifying releases"),
    ("demo", "Running yasp", "Running a public demo"),
    ("building", "Contributing", "Building from source"),
]
SKIP = {"comparison"}  # the site has its own comparison pages


def toml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def github_slug(heading: str) -> str:
    s = re.sub(r"[`*_]", "", heading).strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def zola_slug(heading: str) -> str:
    s = re.sub(r"[`*_]", "", heading).strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


ANCHORS: dict[str, dict[str, str]] = {}  # doc -> GitHub anchor -> Zola anchor


def learn_anchors(stem: str, md: str) -> None:
    table: dict[str, str] = {}
    fence = False
    for line in md.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        m = None if fence else re.match(r"#{1,6}\s+(.+?)\s*$", line)
        if m:
            table.setdefault(github_slug(m.group(1)), zola_slug(m.group(1)))
    ANCHORS[stem] = table


def rewrite_links(md: str, docs: set[str], here: str = "") -> str:
    def link(m: re.Match) -> str:
        bang, text, target = m.group(1), m.group(2), m.group(3)
        if target.startswith("#") and here:
            return f"{bang}[{text}](#{ANCHORS.get(here, {}).get(target[1:], target[1:])})"
        if re.match(r"^[a-z]+:", target) or target.startswith("#") or target.startswith("@"):
            return m.group(0)
        path, _, frag = target.partition("#")
        frag = "#" + frag if frag else ""
        name = path.removeprefix("./")
        if name.endswith(".md") and "/" not in name and name[:-3] in docs:
            if frag:
                frag = "#" + ANCHORS.get(name[:-3], {}).get(frag[1:], frag[1:])
            return f"{bang}[{text}](@/docs/{name}{frag})"
        # anything else in the repository: on GitHub (images raw, so they display)
        clean = (Path("docs") / path).as_posix()
        parts: list[str] = []
        for p in clean.split("/"):
            if p == "..":
                if parts:
                    parts.pop()
            elif p not in (".", ""):
                parts.append(p)
        rel = "/".join(parts)
        if bang:
            return f"![{text}]({REPO}/raw/main/{rel})"
        kind = "tree" if not Path(rel).suffix else "blob"
        return f"[{text}]({REPO}/{kind}/main/{rel}{frag})"

    out, fence = [], False
    for line in md.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        out.append(line if fence else re.sub(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)", link, line))
    return "\n".join(out)


def sync_docs(repo: Path, site: Path) -> None:
    src = repo / "docs"
    dest = site / "content" / "docs"
    dest.mkdir(parents=True, exist_ok=True)
    for old in dest.glob("*.md"):
        if old.name != "_index.md":
            old.unlink()
    files = {p.stem: p for p in src.glob("*.md") if p.stem not in SKIP}
    order = {name: (i, group, short) for i, (name, group, short) in enumerate(ORDER)}
    for stem, path in files.items():
        learn_anchors(stem, path.read_text(encoding="utf-8"))
    for stem, path in sorted(files.items()):
        text = path.read_text(encoding="utf-8")
        m = re.match(r"\s*#\s+(.+)\n", text)
        title = m.group(1).strip() if m else stem.replace("-", " ").capitalize()
        body = text[m.end():] if m else text
        first = next((p.strip() for p in body.split("\n\n") if p.strip() and not p.lstrip().startswith(("#", "```", "|", "-", "<"))), "")
        plain = re.sub(r"\]\([^)]*\)", "]", first)
        plain = re.sub(r"[`*_\[\]]", "", plain).replace("\n", " ")
        desc = ""
        for sentence in re.split(r"(?<=[.!?])\s+", plain):
            if desc and len(desc) + len(sentence) + 1 > 160:
                break
            desc = f"{desc} {sentence}".strip()
        if len(desc) > 160:
            desc = desc[:157].rsplit(" ", 1)[0] + "…"
        weight, group, short = order.get(stem, (100, "Guides", title))
        front = (
            "+++\n"
            f"title = {toml_str(title)}\n"
            f"description = {toml_str(desc)}\n"
            f"weight = {weight + 1}\n"
            "[extra]\n"
            f"group = {toml_str(group)}\n"
            f"short = {toml_str(short)}\n"
            f"source = {toml_str(f'{REPO}/blob/main/docs/{path.name}')}\n"
            "+++\n"
        )
        # the docs use no Zola shortcodes, and some show `{{ … }}` templates: keep them as text
        body = "{% raw %}\n" + rewrite_links(body, set(files), stem) + "\n{% endraw %}\n"
        (dest / path.name).write_text(front + body, encoding="utf-8")
    print(f"docs: {len(files)} pages")


def sync_changelog(repo: Path, site: Path) -> None:
    text = (repo / "CHANGELOG.md").read_text(encoding="utf-8")
    body = re.sub(r"\A#\s+Changelog\s*\n", "", text)
    body = re.sub(r"\n\[[^\]]+\]:\s*https?://\S+", "", body)  # reference links: headings link instead
    body = re.sub(r"^## \[Unreleased\]\s*\n(?=## |\Z)", "", body, flags=re.M)
    body = re.sub(
        r"^## \[(\d[^\]]*)\] - (\S+)",
        lambda m: f"## {m.group(1)} <small>{m.group(2)}</small> {{#v{m.group(1).replace('.', '-')}}}",
        body,
        flags=re.M,
    )
    front = (
        "+++\n"
        'title = "Changelog"\n'
        'description = "Every yasp release: what\'s new, what changed and what was fixed."\n'
        'template = "changelog.html"\n'
        "+++\n"
    )
    body = "{% raw %}\n" + rewrite_links(body, set()) + "\n{% endraw %}\n"
    (site / "content" / "changelog.md").write_text(front + body, encoding="utf-8")
    print("changelog: done")


def sync_version(repo: Path, site: Path) -> None:
    """The newest release: the highest vX.Y.Z tag (pre-releases left out), so the site never
    names a version that's still building. Cargo.toml if the checkout has no tags."""
    import subprocess

    tags = subprocess.run(
        ["git", "-C", str(repo), "tag", "--list", "v*", "--sort=-v:refname"],
        capture_output=True, text=True, check=False,
    ).stdout.split()
    version = next((t[1:] for t in tags if re.fullmatch(r"v\d+\.\d+\.\d+", t)), None)
    if version is None:
        m = re.search(r'^version\s*=\s*"([^"]+)"', (repo / "Cargo.toml").read_text(encoding="utf-8"), re.M)
        if not m:
            sys.exit("no release tag and no version in Cargo.toml")
        version = m.group(1)
    (site / "data").mkdir(exist_ok=True)
    (site / "data" / "yasp.toml").write_text(f'version = "{version}"\n', encoding="utf-8")
    print(f"version: {version}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    repo = Path(sys.argv[1]).resolve()
    site = Path(__file__).resolve().parent.parent
    sync_docs(repo, site)
    sync_changelog(repo, site)
    sync_version(repo, site)
