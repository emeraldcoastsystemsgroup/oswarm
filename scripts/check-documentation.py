#!/usr/bin/env python3
# CHANGE LOG
# -----------------------------------------------------------------------------
# SEQ | AUTHOR | DESCRIPTION
# 1 | maintainer@emeraldcoastsystemsgroup.com | Check public links, diagram parity and reviewed kernel mirrors without an Actions runner.
# 2 | maintainer@emeraldcoastsystemsgroup.com | Refuse obsolete product names in public prose while preserving literal code and technical identifiers; expose the same check to the publication gate.
"""Validate the public documentation; optionally compare a local public kernel mirror."""
import argparse
import hashlib
import html
import json
import pathlib
import posixpath
import re
import subprocess
import urllib.parse
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^\s)]+)\)")


def masked(text):
    """Hide a non-prose region without moving its line numbers."""
    return re.sub(r"[^\n]", " ", text)


def without_fences(text):
    """Hide backtick/tilde fenced blocks, including an unclosed final block."""
    result, fence = [], None
    for line in text.splitlines(keepends=True):
        match = re.match(r"^[ \t]*(?:>[ \t]*)*(?:(?:[-+*]|\d+[.)])[ \t]+)?(`{3,}|~{3,})([^\n]*)", line)
        if fence:
            result.append(masked(line))
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
        elif match:
            fence = match[1]
            result.append(masked(line))
        else:
            result.append(line)
    return "".join(result)


def prose_link(match):
    """Keep visible link labels; a label naming its exact file/repository is an identifier."""
    label, target = match[1], match[2]
    name = posixpath.basename(urllib.parse.urlsplit(target).path.rstrip("/"))
    if label.strip("`") == urllib.parse.unquote(name):
        return masked(match[0])
    start = match.start(2) - match.start()
    end = match.end(2) - match.start()
    return match[0][:start] + masked(target) + match[0][end:]


def prose_tag(match):
    """Hide markup attributes except reader-visible alternative text and titles."""
    result = list(masked(match[0]))
    for attr in re.finditer(r'''\b(?:alt|title|aria-label)\s*=\s*(["'])(.*?)\1''', match[0], re.I | re.S):
        result[attr.start(2):attr.end(2)] = attr[2]
    return "".join(result)


def public_prose(text):
    """Extract prose while retaining visible labels and excluding explicit technical syntax."""
    text = re.sub(r"<!--.*?-->|<(code|pre|script|style)\b[^>]*>.*?</\1\s*>", lambda m: masked(m[0]), text, flags=re.I | re.S)
    text = without_fences(text)
    text = re.sub(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)", lambda m: masked(m[0]), text, flags=re.S)
    text = re.sub(r"(?m)^ {0,3}\[[^\]\n]+\]:[^\n]*", lambda m: masked(m[0]), text)
    text = re.sub(r"\[([^\]\n]+)\]\(([^)\n]+)\)", prose_link, text)
    text = re.sub(r"<[^>]*>", prose_tag, text)
    text = re.sub(r"\b(?:https?://|mailto:)[^\s<>()]+", lambda m: masked(m[0]), text, flags=re.I)
    text = re.sub(r"\boshal(?=\s+--?[A-Za-z][\w-]*(?:[=\s]|$))", lambda m: masked(m[0]), text, flags=re.I)
    text = re.sub(r"[\w./:@*-]+", lambda m: masked(m[0]) if re.search(r"\w[./:_-][\w*]", m[0]) else m[0], text)
    return html.unescape(text)


def public_pages():
    """Inventory tracked public page formats; archives use the same known documentation areas."""
    try:
        listing = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True)
        files = [ROOT / path for path in listing.stdout.decode("utf8").split("\0") if path]
    except (OSError, subprocess.CalledProcessError):
        files = list(ROOT.glob("*.md"))
        for area in ("docs", "diagrams", "install", "terraform"):
            files += list((ROOT / area).rglob("*"))
    return sorted({path for path in files if path.is_file() and path.suffix.lower() in {".md", ".html", ".svg"}})


def check_brand_text(name, text, errors):
    """Refuse the old product name in visible prose and preserve useful line diagnostics."""
    prose = public_prose(text)
    for match in re.finditer(r"\boshal\b", prose, re.I):
        line = prose.count("\n", 0, match.start()) + 1
        errors.append(f"{name}:{line}: product prose names {match[0]!r}; use Open Swarm (literal identifiers belong in code)")


def check_product_brand(pages, errors):
    """Check working pages and optional reviewed mirror pages."""
    for page in pages:
        try:
            name = page.relative_to(ROOT)
        except ValueError:
            name = page.name
        check_brand_text(name, page.read_text(encoding="utf-8-sig"), errors)
    return len(pages)


def committed_pages(ref):
    """Read blobs directly, including export-ignored pages, with no extraction or working-file reads."""
    listing = subprocess.run(["git", "ls-tree", "-rz", "--full-tree", ref], cwd=ROOT, check=True, capture_output=True)
    entries = []
    for row in listing.stdout.split(b"\0"):
        if not row:
            continue
        header, name = row.split(b"\t", 1)
        _, kind, oid = header.split()
        name = name.decode("utf8")
        if kind == b"blob" and pathlib.PurePosixPath(name).suffix.lower() in {".md", ".html", ".svg"}:
            entries.append((name, oid))
    result = subprocess.run(["git", "cat-file", "--batch"], input=b"".join(oid + b"\n" for _, oid in entries), cwd=ROOT, check=True, capture_output=True)
    cursor = 0
    for name, oid in entries:
        end = result.stdout.index(b"\n", cursor)
        header = result.stdout[cursor:end].split()
        if len(header) != 3 or header[:2] != [oid, b"blob"]:
            raise ValueError("Git did not return the requested documentation blob")
        size = int(header[2])
        payload = result.stdout[end + 1:end + 1 + size]
        cursor = end + size + 2
        if len(payload) != size or result.stdout[cursor - 1:cursor] != b"\n":
            raise ValueError("Git returned an incomplete documentation blob")
        yield name, payload.decode("utf-8-sig")


def check_product_brand_ref(ref, errors):
    """Check the exact pushed tree; a changed working file or export-ignore cannot hide a hit."""
    checked = 0
    for name, text in committed_pages(ref):
        check_brand_text(name, text, errors)
        checked += 1
    return checked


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
    parser.add_argument("--brand-only", action="store_true", help="Only check public product names (used by the publication gate)")
    parser.add_argument("--brand-ref", help="Check this exact Git tree; requires --brand-only")
    args = parser.parse_args()
    if args.brand_ref and not args.brand_only:
        parser.error("--brand-ref requires --brand-only")
    pages = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "diagrams/README.md"] + list((ROOT / "docs").rglob("*.md"))
    if args.kernel_mirror:
        pages += list((args.kernel_mirror / "docs/kernel").rglob("*.md"))
    errors = []
    if args.brand_ref:
        branded = check_product_brand_ref(args.brand_ref, errors)
    else:
        brand_pages = public_pages()
        if args.kernel_mirror:
            brand_pages += list((args.kernel_mirror / "docs/kernel").rglob("*.md"))
        branded = check_product_brand(brand_pages, errors)
    if args.brand_only:
        print(json.dumps(dict(brand_pages=branded, errors=errors), indent=2))
        return bool(errors)
    checked = check_links(pages, args.kernel_mirror, errors)
    diagrams = check_diagrams(errors)
    mirrored = check_mirror(args.kernel_mirror, errors) if args.kernel_mirror else None
    print(json.dumps(dict(pages=len(pages), resolved_links=checked, diagrams=diagrams, mirrored_files=mirrored, brand_pages=branded, errors=errors), indent=2))
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
