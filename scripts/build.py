#!/usr/bin/env python3
"""Render apps.json into the static site.

Writes the app table, the JSON-LD, the status line and the dates straight into
index.html (between marker comments), and refreshes sitemap.xml and llms.txt.
Everything ends up as plain HTML, because search and AI crawlers such as
GPTBot, ClaudeBot and PerplexityBot do not run JavaScript.

Run from the repository root:  python3 scripts/build.py
"""
import datetime
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://mixutin.github.io/mirrorworks/"
REPO = "https://github.com/mixutin/mirrorworks"
DESCRIPTION = (
    "Mirrorworks is a collection of open-source replicas of popular Mac apps, "
    "rebuilt from scratch as native macOS apps with the source on GitHub."
)
STATUS_LABELS = {"idea": "Idea", "in-progress": "In progress", "beta": "Beta", "released": "Released"}


def esc(value):
    return html.escape(str(value or ""), quote=True)


def check_url(url, field, app_id):
    if url and not str(url).startswith("https://"):
        sys.exit(f"apps.json: {app_id}.{field} must start with https://")
    return url


def load_apps():
    data = json.loads((ROOT / "apps.json").read_text(encoding="utf-8"))
    apps = data.get("apps", {})
    if not isinstance(apps, dict):
        sys.exit("apps.json: 'apps' must be an object keyed by app id")
    for app_id, app in apps.items():
        for field in ("name", "tagline", "repo"):
            if not app.get(field):
                sys.exit(f"apps.json: {app_id} is missing '{field}'")
        check_url(app["repo"], "repo", app_id)
        check_url(app.get("download"), "download", app_id)
        check_url(app.get("website"), "website", app_id)
    return apps


def render_cards(apps):
    if not apps:
        return (
            '      <article class="card soon rise">\n'
            "        <div>\n"
            '          <span class="num">Coming soon</span>\n'
            "          <h3>The first Mirrorworks app is being built.</h3>\n"
            "          <p>No apps have been released yet. Watch the "
            f'<a href="{REPO}">Mirrorworks repository on GitHub</a> to hear when the first one ships.</p>\n'
            "        </div>\n"
            '        <div class="ghosts" aria-hidden="true"><span></span><span></span><span></span></div>\n'
            "      </article>"
        )
    # One app: wide card plus a "more coming" card. Two: 6/6. Three or more: 4/4/4.
    span = {1: "wide"}.get(len(apps), "" if len(apps) == 2 else "span4")
    cards = []
    for app_id, a in apps.items():
        links = [f'<a href="{esc(a["repo"])}">Source on GitHub</a>']
        if a.get("download"):
            links.append(f'<a href="{esc(a["download"])}">Download</a>')
        meta = []
        if a.get("mirrors"):
            meta.append(f'<span>Alternative to {esc(a["mirrors"])}</span>')
        status = STATUS_LABELS.get(a.get("status"), a.get("status") or "")
        if status:
            meta.append(f'<span class="st">{esc(status)}</span>')
        for field in ("category", "platform"):
            if a.get(field):
                meta.append(f"<span>{esc(a[field])}</span>")
        cards.append(
            f'      <article class="card app {span} rise" id="{esc(app_id)}">\n'
            f'        <div class="icon" aria-hidden="true">{esc(a["name"][:1].upper())}</div>\n'
            f'        <h3><a href="{esc(a.get("website") or a["repo"])}">{esc(a["name"])}</a></h3>\n'
            f'        <p>{esc(a["tagline"])}</p>\n'
            f'        <div class="meta">{"".join(meta)}</div>\n'
            f'        <div class="links">{" · ".join(links)}</div>\n'
            "      </article>"
        )
    if len(apps) == 1:
        cards.append(
            '      <article class="card narrow more rise">\n'
            '        <span class="num">Next</span>\n'
            "        <h3>More replicas on the way.</h3>\n"
            f'        <p>Watch the <a href="{REPO}">Mirrorworks repository</a> to hear when the next one starts.</p>\n'
            '        <div class="ghosts" aria-hidden="true"><span></span><span></span><span></span></div>\n'
            "      </article>"
        )
    return "\n".join(cards)


def render_ld(apps):
    org = {
        "@type": "Organization",
        "@id": SITE + "#org",
        "name": "Mirrorworks",
        "url": SITE,
        "logo": SITE + "assets/icon.png",
        "description": DESCRIPTION,
        "sameAs": [REPO],
    }
    graph = [
        org,
        {
            "@type": "WebSite",
            "@id": SITE + "#website",
            "name": "Mirrorworks",
            "url": SITE,
            "publisher": {"@id": SITE + "#org"},
            "inLanguage": "en",
        },
    ]
    if apps:
        items = []
        for i, (app_id, a) in enumerate(apps.items(), 1):
            app = {
                "@type": "SoftwareApplication",
                "name": a["name"],
                "description": a["tagline"]
                + (f" An open-source alternative to {a['mirrors']}." if a.get("mirrors") else ""),
                "operatingSystem": a.get("platform") or "macOS",
                "applicationCategory": a.get("category") or "UtilitiesApplication",
                "url": SITE + "#" + app_id,
                "codeRepository": a["repo"],
                "author": {"@id": SITE + "#org"},
            }
            if a.get("download"):
                app["downloadUrl"] = a["download"]
            items.append({"@type": "ListItem", "position": i, "item": app})
        graph.append({"@type": "ItemList", "name": "Mirrorworks apps", "itemListElement": items})
    body = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)
    body = body.replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{body}\n</script>'


def render_status(apps):
    released = [a for a in apps.values() if a.get("status") == "released"]
    if released:
        n = len(released)
        return f"{n} app{'s' if n != 1 else ''} released."
    if len(apps) == 1:
        return f"First app in progress: {next(iter(apps.values()))['name']}."
    if apps:
        return f"{len(apps)} apps in progress."
    return "No apps released yet. The first one is in the works."


def replace_block(text, name, new):
    pattern = re.compile(rf"(<!-- {name}:START -->)(.*?)(<!-- {name}:END -->)", re.S)
    if not pattern.search(text):
        sys.exit(f"index.html: markers for {name} not found")
    nl = "\n" if name in ("APPS", "LD") else ""
    return pattern.sub(lambda m: m.group(1) + nl + new + nl + m.group(3), text)


def render_llms(apps):
    lines = [
        "# Mirrorworks",
        "",
        f"> {DESCRIPTION}",
        "",
        "Mirrorworks apps are original code and are not affiliated with Apple or with the makers of any app that inspired them.",
        "",
        "## Links",
        "",
        f"- [Website]({SITE}): what Mirrorworks is, the app list and short answers to common questions",
        f"- [GitHub repository]({REPO}): the master index of all Mirrorworks apps",
        f"- [apps.json]({SITE}apps.json): machine-readable list of every app and its repository",
        "",
        "## Apps",
        "",
    ]
    if apps:
        for a in apps.values():
            alt = f" Open-source alternative to {a['mirrors']}." if a.get("mirrors") else ""
            lines.append(f"- [{a['name']}]({a['repo']}): {a['tagline']}{alt}")
    else:
        lines.append("- No apps released yet. The first one is in the works.")
    return "\n".join(lines) + "\n"


def main():
    apps = load_apps()
    today = datetime.date.today()
    index = ROOT / "index.html"
    text = index.read_text(encoding="utf-8")
    text = replace_block(text, "APPS", render_cards(apps))
    text = replace_block(text, "LD", render_ld(apps))
    text = replace_block(text, "STATUS", render_status(apps))
    text = replace_block(text, "DATE", f"{today.day} {today:%B %Y}")
    text = re.sub(r'<time datetime="[0-9-]+">', f'<time datetime="{today.isoformat()}">', text)
    index.write_text(text, encoding="utf-8")

    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url>\n    <loc>{SITE}</loc>\n    <lastmod>{today.isoformat()}</lastmod>\n  </url>\n"
        "</urlset>\n",
        encoding="utf-8",
    )
    (ROOT / "llms.txt").write_text(render_llms(apps), encoding="utf-8")
    print(f"Built site with {len(apps)} app(s).")


if __name__ == "__main__":
    main()
