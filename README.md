# Mirrorworks

**Familiar Mac apps, rebuilt from scratch.**

Mirrorworks is a collection of open-source replicas of popular Mac apps. Each
one is rebuilt from scratch as a native macOS app, and its source is on GitHub.

This repository is the master index: it holds the list of every Mirrorworks app
and the website that shows them.

**Website:** https://mixutin.github.io/mirrorworks/

> Mirrorworks apps are original code and are not affiliated with, endorsed by
> or connected to Apple Inc. or the makers of any app they take inspiration
> from.

## Apps

| App | What it does | Alternative to | Status |
|-----|--------------|----------------|--------|
| [Decanter](https://github.com/mixutin/decanter) | Run Windows programs on your Mac with Wine | CrossOver | In progress |

## Adding an app: `apps.json`

[`apps.json`](apps.json) is a dictionary of every app, keyed by a short id
(lowercase, with hyphens). Add an entry and push to `main`: a GitHub Action
runs `scripts/build.py`, which writes the app cards, structured data,
`sitemap.xml` and `llms.txt` into the site and commits them.

```json
{
  "apps": {
    "example-app": {
      "name": "Example App",
      "mirrors": "Some Mac App",
      "tagline": "One plain sentence about what it does.",
      "repo": "https://github.com/mixutin/example-app",
      "status": "in-progress",
      "category": "Productivity",
      "platform": "macOS 14+",
      "download": "https://github.com/mixutin/example-app/releases/latest"
    }
  }
}
```

| Field      | Required | Meaning |
|------------|----------|---------|
| `name`     | yes | Display name |
| `mirrors`  | no  | The app it is a replica of, shown as "Alternative to …" |
| `tagline`  | yes | One-line description, shown on the card and used by search engines |
| `repo`     | yes | The app's GitHub repository (`https://` link) |
| `status`   | no  | `idea`, `in-progress`, `beta` or `released` |
| `category` | no  | e.g. Productivity, Media, Developer, Utilities |
| `platform` | no  | Minimum macOS version, e.g. `macOS 14+` |
| `download` | no  | Link to a release or `.dmg` |
| `website`  | no  | The app's own page, if it has one |

To build locally instead: `python3 scripts/build.py`.

## Website

A single static page served by GitHub Pages from the `main` branch root. No
framework and no build step besides `scripts/build.py`. Everything a search
engine or AI assistant needs is in the HTML itself, because AI crawlers do not
run JavaScript; the script only adds the card tilt and fade-in effects.

| File | Purpose |
|------|---------|
| `index.html` | The site |
| `404.html` | Not-found page |
| `apps.json` | The app dictionary |
| `sitemap.xml` | Generated; submit to Google Search Console and Bing Webmaster Tools |
| `llms.txt` | Generated plain-text summary for AI tools that read it |
| `assets/` | Icon and social sharing image |
| `SEO.md` | How the site is optimised and what to do next to be found |

Preview locally with `python3 -m http.server 8000` and open http://localhost:8000.
