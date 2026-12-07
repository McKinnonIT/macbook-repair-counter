# MacBook repair counter

A single-page "days since last MacBook repair" tile for Zabbix dashboards, hosted on
GitHub Pages and shown with a **URL widget**, like
[bell-timetable](https://github.com/McKinnonIT/bell-timetable).

**Page:** <https://mckinnonit.github.io/macbook-repair-counter/>

## How it works

- `.github/workflows/update.yml` runs hourly. It runs `fetch.py`, which asks the
  Shelf API (`/api/v1/repairs`, newest first) for the latest non-cancelled repair
  on a device whose model matches `MacBook`. The job writes only that repair's
  date to `data.json` and commits it when it changes.
- `index.html` reads `data.json` and counts the days in the viewer's browser.
- The Shelf token lives in the `SHELF_TOKEN` Actions secret. It never reaches the page.
- The job pings healthchecks.io (`HC_PING_URL` secret) on success and `/fail` on error.

## Settings

| Where | Name | Value |
|-------|------|-------|
| Actions secret | `SHELF_TOKEN` | Read-only Shelf API token (Settings → API tokens in Shelf) |
| Actions secret | `HC_PING_URL` | healthchecks.io ping URL for this job |
| Actions variable (optional) | `SHELF_URL` | Defaults to `https://shelf.mckinnon.sc` |

## Page options

| Parameter | Default | Effect |
|-----------|---------|--------|
| `theme` | `dark` | `dark` or `light` |
| `amber` | `7` | Days at which the number turns from red to amber |
| `green` | `30` | Days at which it turns green |

Example: `…/macbook-repair-counter/?theme=dark&amber=7&green=30`

## Embedding in Zabbix

Dashboard → **Edit dashboard** → **Add widget** → Type **URL**, and paste the page URL.
If the widget is blank, see the iframe sandboxing note in the bell-timetable README.
