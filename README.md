# Macro dashboard

An interactive dashboard that compares **consumer price inflation** and **real GDP growth** across countries, using data from the [World Bank API](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392).

**Live site:** https://nnazarii7.github.io/macro-dashboard/

## Features

- Overlaid line charts (one per indicator) with a shared hover crosshair and tooltip
- Searchable country picker covering every World Bank country and region (up to 8 at once)
- Year range selector with 10y / 25y / All presets
- Cards with each country's latest value and the change from the year before
- Data table view, light and dark themes, works on phones
- Remembers your selection between visits

## How it works

Everything is in one file, `index.html` (HTML for structure, CSS for the look, JavaScript for behaviour). It is commented section by section for learning.

1. On load, the page requests fresh data from `api.worldbank.org` (the API allows browser requests from any site).
2. If that fails (offline, or a host that blocks outside requests), it falls back to `data.json`, a snapshot of the same data.
3. Charts are drawn as plain SVG, with no chart library.

No build step and no dependencies: it's just static files.

## Run it locally (VS Code)

1. Clone: in VS Code press `Ctrl+Shift+P` (Mac: `Cmd+Shift+P`), choose **Git: Clone**, and paste `https://github.com/nnazarii7/macro-dashboard.git`.
2. Install the **Live Server** extension.
3. Right-click `index.html` and choose **Open with Live Server**.

## Customise

All settings are at the top of the `<script>` in `index.html`:

| To… | Change |
|---|---|
| Add an indicator (e.g. unemployment `SL.UEM.TOTL.ZS`) | Add a line to `INDICATORS` |
| Change the starting countries | Edit `DEFAULT_COUNTRIES` (ISO 3-letter codes) |
| Rename a country | Add it to `SHORT_NAMES` |
| Change how many years show first | `DEFAULT_SPAN` |

Browse indicator codes at [data.worldbank.org/indicator](https://data.worldbank.org/indicator).

## Refresh the offline snapshot

Only needed for the fallback `data.json`; the live site fetches fresh data by itself.

```bash
mkdir -p raw
for ind in FP.CPI.TOTL.ZG NY.GDP.MKTP.KD.ZG; do
  curl -s "https://api.worldbank.org/v2/country/all/indicator/$ind?format=json&date=1980:2025&per_page=20000" -o raw/$ind.json
done
curl -s "https://api.worldbank.org/v2/country?format=json&per_page=400" -o raw/countries.json
python3 scripts/build_snapshot.py raw data.json FP.CPI.TOTL.ZG NY.GDP.MKTP.KD.ZG
```

## Data source

World Bank, World Development Indicators:
[Inflation, consumer prices (annual %)](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG) and
[GDP growth (annual %)](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG).
Figures are annual, so they update a few times a year as the World Bank publishes revisions.

## Ideas for next versions

- Unemployment rate as a third indicator
- Shaded recession years
- Index view (rebase to 100) and export of the chart as an image
