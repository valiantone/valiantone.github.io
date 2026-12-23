#!/usr/bin/env python3
"""Mirror Zola posts to dev.to, and write paste-ready files for HackerNoon and Substack.

The blog at BASE_URL is canonical. Every mirror points its canonical URL back at the post.

- dev.to: created or updated through the dev.to API. Saved as drafts unless --publish is given.
- HackerNoon, Substack: no public write API was found, so the post is written to
  mirror-out/<platform>/<slug>.md to paste or import by hand.

Posts with draft = true are skipped. Posts that still contain Zola shortcodes are refused,
because the mirror would show the raw {{ ... }} text.
"""
import argparse
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10 and older
    import tomli as tomllib

BASE_URL = "https://blog.bifunctional.xyz"
DEVTO_API = "https://dev.to/api"
REPO = pathlib.Path(__file__).resolve().parent.parent
POSTS = REPO / "content" / "posts"

SHORTCODE = re.compile(r"{{.*?}}|{%.*?%}", re.S)


def canonical_url(slug):
    return f"{BASE_URL}/posts/{slug}/"


def load_post(path):
    text = path.read_text(encoding="utf-8")
    parts = text.split("+++", 2)
    if len(parts) < 3 or parts[0].strip() != "":
        raise ValueError("no +++ front matter")
    return tomllib.loads(parts[1]), parts[2].lstrip("\n")


# Inline SVG figures cannot be shown off-site, so a mirror swaps each figure block for the PNG
# of the same figure, served from this repo. Files: figure-sources/png/<name>-light.png.
# A post with figures must be listed here, or the mirror stops rather than send raw SVG.
FIGURE_FILES = {
    "vector-step-agent-memory": [
        "fig1-write-and-read",
        "fig2-vector-step",
        "fig3-calls-and-model-swing",
        "fig4-layer-outside-model",
    ],
    "mistral-5-flash-nano-capability-tests": [
        "mistral5-fig1-index-weights",
        "mistral5-fig2-capabilities",
        "mistral5-fig3-tool-calling",
        "mistral5-fig4-cost",
    ],
}
FIGURE_BASE = "https://raw.githubusercontent.com/valiantone/valiantone.github.io/main/figure-sources/png"
FIGURE_BLOCK = re.compile(r'<figure class="fig-inline">.*?</figure>', re.S)
FIGURE_CAPTION = re.compile(r"<figcaption>(.*?)</figcaption>", re.S)


def swap_figures(body, slug):
    blocks = list(FIGURE_BLOCK.finditer(body))
    if not blocks:
        return body
    names = FIGURE_FILES.get(slug)
    if names is None or len(names) != len(blocks):
        raise ValueError(
            f"{len(blocks)} inline figure(s) and no matching PNG list in FIGURE_FILES; add the PNGs and list them"
        )
    out, last = [], 0
    for match, name in zip(blocks, names):
        caption = FIGURE_CAPTION.search(match.group(0))
        text = re.sub(r"\s+", " ", caption.group(1)).strip() if caption else name
        out.append(body[last:match.start()])
        out.append(f"![{text}]({FIGURE_BASE}/{name}-light.png)\n\n*{text}*")
        last = match.end()
    out.append(body[last:])
    return "".join(out)


SERIES_NOTE = re.compile(r"\A\s*(\*Part (\d+) of [^\n]*\*)\s*\n", re.S)


def render_body(body, slug, title=None):
    if SHORTCODE.search(body):
        raise ValueError("contains Zola shortcodes; replace them with plain markdown before mirroring")
    body = swap_figures(body, slug)
    # Root-relative links and images (/images/x.png) need the blog domain to work off-site.
    body = re.sub(r"\]\((/[^)]*)\)", lambda m: f"]({BASE_URL}{m.group(1)})", body)
    # A series note at the top ("*Part 2 of a short series ... Part 1 is [..](..).*") moves to the
    # footer on a mirror, with a link to this part, so the post opens on its own first line.
    series = ""
    note = SERIES_NOTE.match(body)
    if note:
        body = body[note.end():].lstrip("\n")
        text = note.group(1).rstrip("*").rstrip()
        if title:
            text += f" Part {note.group(2)} is [{title}]({canonical_url(slug)})."
        series = f"\n\n*{text.lstrip('*')}*"
    footer = f"\n\n---\n\nOriginally published at [blog.bifunctional.xyz]({canonical_url(slug)}).{series}"
    return body.rstrip() + footer + "\n"


def devto_tags(tags):
    out = []
    for tag in tags:
        clean = re.sub(r"[^a-z0-9]", "", tag.lower())
        if clean and clean not in out:
            out.append(clean)
    return out[:4]  # dev.to allows at most four tags


def devto_request(method, path, key, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(
        DEVTO_API + path,
        data=data,
        method=method,
        headers={
            "api-key": key,
            "Accept": "application/json",
            "Content-Type": "application/json",
            "User-Agent": "blog-mirror",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def existing_devto_articles(key):
    """Map canonical URL to dev.to article id, so reruns update instead of duplicating."""
    found = {}
    page = 1
    while True:
        batch = devto_request("GET", f"/articles/me/all?per_page=100&page={page}", key)
        for article in batch:
            if article.get("canonical_url"):
                found[article["canonical_url"]] = article["id"]
        if len(batch) < 100:
            return found
        page += 1


ALL_PLATFORMS = ("devto", "hackernoon", "substack")


def markdown_to_html(md):
    try:
        import markdown
    except ModuleNotFoundError:
        raise RuntimeError("the markdown package is needed for --html; run with: uv run --python 3.11 --with markdown scripts/mirror.py ...")
    return markdown.markdown(md, extensions=["tables", "fenced_code"])


def write_manual(out_dir, slug, title, canon, md, platforms, html=False):
    for platform in platforms:
        if platform == "devto":
            continue
        folder = out_dir / platform
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"{slug}.md").write_text(
            f"Title: {title}\nCanonical: {canon}\n\n{md}", encoding="utf-8"
        )
        if html:
            # Open this file in a browser, select all, copy, and paste into the platform editor.
            # Pasting HTML keeps headings, links and emphasis that plain Markdown would lose.
            page = (
                f"<!doctype html><meta charset='utf-8'><title>{title}</title>"
                f"<p><b>{title}</b><br>Canonical: <a href='{canon}'>{canon}</a></p><hr>"
                f"{markdown_to_html(md)}"
            )
            (folder / f"{slug}.html").write_text(page, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", help="post files to mirror, e.g. content/posts/2026-12-07-x.md")
    ap.add_argument("--all", action="store_true", help="mirror every post in content/posts")
    ap.add_argument("--publish", action="store_true", help="publish on dev.to instead of saving drafts")
    ap.add_argument("--dry-run", action="store_true", help="render and write manual files; no dev.to calls")
    ap.add_argument("--out", default=str(REPO / "mirror-out"), help="output folder for manual files")
    ap.add_argument("--html", action="store_true", help="also write formatted HTML for copy and paste (needs markdown)")
    ap.add_argument(
        "--platforms",
        default=",".join(ALL_PLATFORMS),
        help="comma-separated subset of: devto, hackernoon, substack (default: all three)",
    )
    args = ap.parse_args()

    platforms = [p.strip() for p in args.platforms.split(",") if p.strip()]
    unknown = [p for p in platforms if p not in ALL_PLATFORMS]
    if unknown:
        sys.exit(f"unknown platform(s): {', '.join(unknown)}")

    paths = sorted(POSTS.glob("*.md")) if args.all else [pathlib.Path(f) for f in args.files]
    if not paths:
        print("nothing to mirror")
        return 0

    use_devto = "devto" in platforms and not args.dry_run
    key = os.environ.get("DEVTO_API_KEY", "")
    if use_devto and not key:
        sys.exit("DEVTO_API_KEY is not set (run with --platforms hackernoon,substack or --dry-run to skip dev.to)")

    existing = existing_devto_articles(key) if use_devto else {}
    out_dir = pathlib.Path(args.out)
    errors = 0

    for path in paths:
        path = path if path.is_absolute() else REPO / path
        if path.name.startswith("_"):  # Zola section files such as _index.md are not posts
            continue
        try:
            meta, body = load_post(path)
        except (ValueError, tomllib.TOMLDecodeError) as exc:
            print(f"ERROR {path.name}: {exc}", file=sys.stderr)
            errors += 1
            continue

        if meta.get("draft"):
            print(f"skip draft: {path.name}")
            continue

        # Mirroring is opt-in per post: [extra] mirror = ["devto", "hackernoon", "substack"].
        selected = meta.get("extra", {}).get("mirror", [])
        bad = [p for p in selected if p not in ALL_PLATFORMS]
        if bad:
            print(f"ERROR {path.name}: unknown mirror platform(s) in [extra] mirror: {', '.join(bad)}", file=sys.stderr)
            errors += 1
            continue
        post_platforms = [p for p in platforms if p in selected]
        if not post_platforms:
            print(f"skip (not selected for these platforms): {path.name}")
            continue

        # Zola uses the front matter slug, or the file name without its date prefix.
        slug = meta.get("slug") or re.sub(r"^\d{4}-\d{2}-\d{2}-", "", path.stem)
        title = meta.get("title", path.stem)
        canon = canonical_url(slug)
        try:
            md = render_body(body, slug, title)
        except ValueError as exc:
            print(f"ERROR {path.name}: {exc}", file=sys.stderr)
            errors += 1
            continue

        manual = [p for p in post_platforms if p != "devto"]
        if manual:
            try:
                write_manual(out_dir, slug, title, canon, md, manual, html=args.html)
            except RuntimeError as exc:
                print(f"ERROR {path.name}: {exc}", file=sys.stderr)
                errors += 1
                continue

        if "devto" not in post_platforms:
            print(f"wrote manual copies: {path.name} -> {', '.join(manual)}")
            continue

        if args.dry_run:
            print(f"dry run: {path.name} -> dev.to canonical {canon}")
            continue

        payload = {
            "article": {
                "title": title,
                "body_markdown": md,
                "published": args.publish,
                "description": meta.get("description", ""),
                "tags": devto_tags(meta.get("taxonomies", {}).get("tags", [])),
                "canonical_url": canon,
            }
        }
        try:
            if canon in existing:
                res = devto_request("PUT", f"/articles/{existing[canon]}", key, payload)
                verb = "updated"
            else:
                res = devto_request("POST", "/articles", key, payload)
                verb = "created"
            state = "published" if args.publish else "draft"
            print(f"dev.to {verb} ({state}): {res.get('url')}")
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode(errors="replace")[:300]
            print(f"ERROR {path.name}: dev.to HTTP {exc.code}: {detail}", file=sys.stderr)
            errors += 1

    print(f"manual files written to {out_dir}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
