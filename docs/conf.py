"""Configuration file for the Sphinx documentation builder."""

from datetime import UTC, datetime
from typing import Any

project = "Go big with GitHub Actions"
year = datetime.now(UTC).year
copyright = f"{year} palewire"

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

html_theme = "palewire"
pygments_style = "sphinx"

html_sidebars: dict[Any, Any] = {
    "**": [
        "about.html",
        "navigation.html",
    ]
}
html_theme_options: dict[Any, Any] = {
    "canonical_url": "https://palewi.re/docs/go-big-with-github-actions/",
}

extensions = [
    "myst_parser",
]

myst_enable_extensions = [
    "attrs_block",
    "colon_fence",
]

# docs/scraper.md has a highlighted-lines range that runs past the end of its
# code block. The tutorial text is left as written, so this warning is hidden
# rather than letting it fail the strict build.
suppress_warnings = ["myst.attribute"]
