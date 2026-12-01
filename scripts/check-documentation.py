#!/usr/bin/env python3
# CHANGE LOG
# -----------------------------------------------------------------------------
# SEQ | AUTHOR | DESCRIPTION
# 1 | maintainer@emeraldcoastsystemsgroup.com | Check public links, diagram parity and reviewed kernel mirrors without an Actions runner.
"""Validate the public documentation; optionally compare a local public kernel mirror."""
import argparse
import hashlib
import html
import json
import pathlib
import posixpath
import re
import urllib.parse
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^\s)]+)\)")


def anchors(path):
    """Return GitHub-style heading anchors, including duplicate suffixes."""
    body = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8-sig"), flags=re.S)
    counts, result = {}, set()
    for line in body.splitlines():
        match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if not match:
            continue
        title = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", match[1])
        slug = re.sub(r"[^\w\- ]", "", html.unescape(title).lower()).replace(" ", "-")
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        result.add(slug + (f"-{count}" if count else ""))
    return result


def check_links(pages, mirror, errors):
    """Resolve local links and public cross-repository links when a mirror is supplied."""
    checked = 0
    for page in pages:
        for match in LINK.finditer(page.read_text(encoding="utf-8-sig")):
            target = urllib.parse.urlsplit(match[1])
            resolved = None
            if not target.scheme and not target.netloc:
                resolved = page.parent / urllib.parse.unquote(target.path) if target.path else page
            elif target.netloc == "github.com":
                parts = target.path.strip("/").split("/", 4)
                if len(parts) == 5 and parts[0] == "emeraldcoastsystemsgroup" and parts[3] == "main":
                    base = ROOT if parts[1] == "oswarm" else mirror if parts[1] == "oshal" else None
                    if base:
                        resolved = base / urllib.parse.unquote(parts[4])
            if resolved is None:
                continue
            checked += 1
            if not resolved.exists():
                errors.append(f"{page.name}: missing target {match[1]}")
            elif target.fragment and resolved.suffix == ".md" and urllib.parse.unquote(target.fragment) not in anchors(resolved):
                errors.append(f"{page.name}: missing anchor {match[1]}")
    return checked


def check_diagrams(errors):
    """Require matching sources, embedded diagrams, viewers and safe source-bound SVGs."""
    sources = list((ROOT / "diagrams").glob("*.mmd"))
    for source in sources:
        raw = source.read_text(encoding="utf8")
        viewer = source.with_suffix(".html").read_text(encoding="utf8")
        embedded = re.search(r"^const SRC = (.*);$", viewer, re.M)
        if not embedded or json.loads(embedded[1]).strip() != raw.strip():
            errors.append(f"{source.stem}: viewer source differs")
        svg = source.with_suffix(".svg")
        tree = ET.parse(svg)
        for node in tree.iter():
            if node.tag.rsplit("}", 1)[-1] in {"script", "foreignObject", "image", "iframe"}:
                errors.append(f"{svg.name}: unsafe or nonportable element")
            for attr, value in node.attrib.items():
                if attr.startswith("on") or (attr.endswith("href") and not value.startswith("#")):
                    errors.append(f"{svg.name}: active or external reference")
        digest = hashlib.sha256(raw.strip().encode()).hexdigest()
        if f"Mermaid source SHA-256: {digest}" not in svg.read_text(encoding="utf8"):
            errors.append(f"{svg.name}: missing or stale source identity")
        page = ROOT / "docs/processes" / f"{source.stem}.md"
        if page.exists():
            block = re.search(r"```mermaid\n(.*?)\n```", page.read_text(encoding="utf-8-sig"), re.S)
            if not block or block[1].strip() != raw.strip():
                errors.append(f"{page.name}: embedded Mermaid differs")
    return len(sources)


def mirror_text(text, src, dst, mapping):
    """Rewrite relative public master links to their reviewed mirror equivalents."""
    def link(match):
        target = urllib.parse.urlsplit(match[1])
        if target.scheme or match[1].startswith("#"):
            return match[0]
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(src), target.path))
        new = posixpath.relpath(mapping[resolved], posixpath.dirname(dst)) if resolved in mapping else "https://github.com/emeraldcoastsystemsgroup/oswarm/blob/main/" + resolved
        return "](" + new + ("#" + target.fragment if target.fragment else "") + ")"
    return LINK.sub(link, text).strip()


def check_mirror(mirror, errors):
    """Check the explicit public-only mapping; no private source checkout is an input."""
    maintenance = mirror / "docs/kernel/MAINTENANCE.md"
    mapping = dict(re.findall(r"\| `([^`]+)` \| `([^`]+)` \|", maintenance.read_text(encoding="utf8")))
    if not mapping:
        errors.append("Kernel mirror mapping is empty")
    for src, dst in mapping.items():
        original, copied = ROOT / src, mirror / dst
        if not original.is_file() or not copied.is_file():
            errors.append(f"Mirror mapping missing: {src}")
            continue
        if original.suffix == ".md":
            expected = mirror_text(original.read_text(encoding="utf8"), src, dst, mapping)
            actual = copied.read_text(encoding="utf8").split("\n\n---\n\nReviewed public kernel documentation.")[0].strip()
            if actual != expected:
                errors.append(f"Mirror text drift: {src}")
        elif original.read_bytes() != copied.read_bytes():
            errors.append(f"Mirror asset drift: {src}")
    return len(mapping)


def main():
    """Run documentation checks locally and return a machine-readable scoped result."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kernel-mirror", type=pathlib.Path, help="Local public oshal checkout")
    args = parser.parse_args()
    pages = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "diagrams/README.md"] + list((ROOT / "docs").rglob("*.md"))
    if args.kernel_mirror:
        pages += list((args.kernel_mirror / "docs/kernel").rglob("*.md"))
    errors = []
    checked = check_links(pages, args.kernel_mirror, errors)
    diagrams = check_diagrams(errors)
    mirrored = check_mirror(args.kernel_mirror, errors) if args.kernel_mirror else None
    print(json.dumps(dict(pages=len(pages), resolved_links=checked, diagrams=diagrams, mirrored_files=mirrored, errors=errors), indent=2))
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
