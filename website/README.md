# Research website

The root `index.html`, `website/style.css`, and `website/app.js` form a static, dependency-free research site. The site reads the canonical `data/processed/healthcare_workforce_v2.json` and uses relative paths so GitHub project Pages work. No tokens, analytics, external chart libraries, or remote fonts are required.

## Build and preview
Run `python scripts/build_website.py`, then serve `dist` with any static HTTP server. Opening index.html directly with a file URL may prevent JSON fetching.

## GitHub Pages
In repository **Settings → Pages → Build and deployment**, select **GitHub Actions**. Run the **Deploy research website** workflow, or push a website/data change to main. Availability depends on the repository plan and Pages settings. Do not change repository visibility merely to enable Pages without the owner's decision.

The deployment artifact contains only the website and the approved v2 JSON, not source workbooks. The full-report and reproduction links point to GitHub and require repository access if the repository is private. A publicly accessible Pages site exposes its bundled JSON even if the source repository is private; choose Pages access settings accordingly.

## Features
- Responsive research overview and validated sample coverage.
- SVG scatterplots for wages, log employment, and projected percentage growth.
- Search, occupational-group filtering, sorting, selection, and CSV export.
- Five regression specifications with HC3 standard errors and model comparison.
- Assumption-only time-savings calculator.
- Classification exclusions, methodology, source links, and JSON download.

## Data contract
The site expects schema version 2, 73 original occupations, and 62 comparable observations. Excluded outcomes remain null. Projections cover the whole 2025–2035 period; they are not AI-attributed growth. Update validation and presentation if a later dataset changes the sample.
