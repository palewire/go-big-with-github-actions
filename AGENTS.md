# Agent Guide

This repository is a tutorial + reference implementation for “Go big with GitHub Actions”.
It contains:

- A Sphinx documentation site under `docs/` (published to https://palewi.re/docs/go-big-with-github-actions/).
- Example GitHub Actions workflows under `.github/workflows/` demonstrating scraping, matrices, Pages deploys, and custom EC2 runners.
- A small Observable Framework dashboard under `site/` used in the deployment chapter.
- Sample scraped datasets under `data/`.

If you are an automated coding agent working in this repo, optimize for small, reviewable changes and keep the tutorial narrative consistent with the example code.

## What changes are “in scope”

Common, safe changes:

- Fix typos and broken links in `docs/`.
- Update or correct workflow YAML examples in `.github/workflows/`.
- Update the Observable app in `site/` (content, build config, small UX improvements).
- Refresh documentation build/deploy automation.

Changes to avoid unless explicitly requested:

- Large refactors of the tutorial structure or tone.
- Renaming workflow files or chapter filenames (links/bookmarks may break).
- Introducing new heavy dependencies.

## Project layout

- `docs/`: Sphinx + MyST markdown documentation.
  - Primary entry point: `docs/index.md`
  - Sphinx config: `docs/conf.py`
  - Build output (local): `docs/_build/`
- `.github/workflows/`: Example Actions workflows used by the tutorial.
  - Docs build/deploy: `.github/workflows/docs.yaml`
  - Scrape + Pages deploy: `.github/workflows/scrape-and-deploy.yaml`
  - Matrix scraping example: `.github/workflows/scraper-with-matrix.yaml`
  - EC2 runner examples: `.github/workflows/reusable-ec2-job.yaml`, `.github/workflows/ec2-custom-runner.yaml`
- `site/`: Observable Framework app used for the dashboard deployment chapter.
  - Config: `site/observablehq.config.js`
  - Source: `site/src/` (Markdown pages + data loaders/static data)
  - Build output: `site/dist/` (generated)
- `data/`: Scraper outputs committed by workflows (CSV files).

## Skills

This repo includes reusable skills in the `skills/` directory that agents can use to accomplish tasks more efficiently.

### Browser Screenshots (`skills/browser-screenshots/`)

Use this skill to capture screenshots for the tutorial documentation. Screenshots are stored in `docs/_static/` and can be embedded in the Sphinx documentation.

**Installation (one-time):**

```bash
npm install playwright
npx playwright install chromium
```

**Common use cases for this project:**

```bash
# Capture GitHub Actions pages for tutorials
node skills/browser-screenshots/scripts/capture.cjs \
  --url https://github.com/palewire/go-big-with-github-actions/actions \
  --output docs/_static/actions-homepage.png

# Capture workflow runs with highlighting
node skills/browser-screenshots/scripts/capture.cjs \
  --url https://github.com/palewire/go-big-with-github-actions/actions/workflows/scrape-and-deploy.yaml \
  --highlight ".workflow-run-status" \
  --output docs/_static/workflow-status.png

# Capture GitHub Pages settings
node skills/browser-screenshots/scripts/capture.cjs \
  --url https://github.com/palewire/go-big-with-github-actions/settings/pages \
  --output docs/_static/pages-settings.png

# Capture local Observable dashboard during development
node skills/browser-screenshots/scripts/capture.cjs \
  --url http://localhost:3000 \
  --output docs/_static/dashboard-preview.png
```

**Embedding in docs:**

After capturing, embed in MyST markdown:

```markdown
![GitHub Actions homepage](/_static/actions-homepage.png)
```

See `skills/browser-screenshots/SKILL.md` for full documentation including options for dark mode, full-page captures, element selection, and JavaScript execution.

## Tooling

### Python (docs)

- Python requirement: **3.13** (see `pyproject.toml`).
- Dependency manager: **uv** (see `uv.lock`).
- Docs stack: Sphinx + MyST.

### JavaScript (dashboard)

- Node requirement: `>=18` (the workflows use Node **20.11**).
- Package manager: npm (see `site/package.json`).

### Formatting / linting

This repo uses `pre-commit`, Ruff, ty, actionlint, zizmor and detect-secrets
(see `.pre-commit-config.yaml`). Run the checks through `make`, not by hand:

```sh
make bootstrap  # Install locked dependencies and set up this checkout
make check      # Fast, non-mutating lint, format, type and workflow checks
make verify     # Everything CI runs: checks, tests and a strict docs build
make hooks      # Run every pre-commit hook (may modify files)
```

Use `make fix` or `make format` only when changes to source files are intended.

Tutorial protection rules:

- Never reword the tutorial text, change code samples students are meant to
  type, or change the commands the docs teach just to satisfy a tool.
- `scrape.ipynb` is excluded from Ruff. Do not reformat notebooks.
- The example workflows under `.github/workflows/` are teaching material.
  `zizmor.yml` ignores the findings that would change what they teach, with a
  comment explaining why. Only `docs.yaml` is hardened.
- `make verify` builds the docs with warnings treated as errors.

### Lint and type suppressions

`make check` includes `make suppression-check`. It lists every `# noqa`,
`# ty: ignore[...]` and `# type: ignore` comment in the Python files and
compares the list with `scripts/suppression_baseline.json`. It fails when a
suppression is new. Never add one just to make a check pass. If one is truly
needed, name the rule and the reason, for example
`# noqa: S603 - fixed argument list`, and get a reviewer to agree before running
`uv run python scripts/check_suppression_inventory.py --write-baseline --allow-growth`.

### Worktrees and agent skills

`make bootstrap` is safe to re-run. It links `.claude/skills` to
`.github/skills` (code-review and work-safely). `make prune-worktrees` lists
finished worktrees that are safe to remove. The `skills/browser-screenshots/`
skill is separate and is used only for tutorial screenshots.

Ask a person before publishing, deploying, tagging or releasing anything.
Pushes to `main` deploy the docs to S3 through `docs.yaml`.

### Observable dashboard (site)

- Install deps:
  - `npm install --prefix site`
- Local preview server:
  - `npm run dev --prefix site`
- Build static output:
  - `npm run build --prefix site`

## CI / automation notes

### Docs pipeline

- `.github/workflows/docs.yaml` builds Sphinx docs using `uv sync` and uploads artifacts.
- On `main`, it deploys to S3 using `datadesk/delivery-deploy-action@v1`.
- Deployment requires AWS secrets (`DOCS_AWS_*`) configured in the GitHub repo settings.

### Scrape + deploy pipeline

- `.github/workflows/scrape-and-deploy.yaml`:
  - Scrapes Iowa WARN data using `warn-scraper` and commits results into `data/`.
  - Builds the Observable site and deploys it to GitHub Pages.

When editing this workflow, keep in mind:

- It uses `permissions: contents: write` to allow committing scraped data.
- Pages deploy uses `actions/upload-pages-artifact` + `actions/deploy-pages`.

### Matrix scraping example

- `.github/workflows/scraper-with-matrix.yaml` demonstrates:
  - `strategy.matrix` to run multiple scrapes in parallel.
  - Artifact fan-in and a follow-up commit job.

### EC2 runner example

- `.github/workflows/reusable-ec2-job.yaml` provisions an ephemeral self-hosted runner on AWS EC2 via `machulav/ec2-github-runner@v2`.
- `.github/workflows/ec2-custom-runner.yaml` calls the reusable workflow.

These workflows are tutorial examples; treat them as reference code and be cautious about changing default regions/AMI IDs/instance types without a specific request.

## Conventions for agents

- Prefer minimal diffs that preserve the tutorial’s intent.
- Keep workflow examples readable: clear step names, consistent quoting, and stable action versions.
- Avoid changing public URLs and file names referenced by the docs unless you also update links and navigation.
- Do not commit generated build artifacts such as `docs/_build/` or `site/dist/`.
- If you adjust dependencies:
  - For Python: update `pyproject.toml` and regenerate `uv.lock` (via `uv sync`).
  - For Node: update `site/package.json` and `site/package-lock.json` if present.

## Quick “sanity check” before opening a PR

- `make verify` (checks, tests, and a strict docs build)
- If you touched `site/`: `npm run build --prefix site`
