"""Replace a marker in a section's index page with a summary of its guidelines.

The summary is built from the highlighted one-sentence guideline under each
second-level heading of the pages in the same nav section, so the wording only
ever lives in one place.
"""

import posixpath
import re

from markdown.extensions.toc import slugify
from mkdocs.structure.pages import Page

MARKER = "<!-- guideline-summary -->"
UNCONFIRMED_ICON = ':material-progress-question:{ title="Unconfirmed guideline" }'
UNCONFIRMED_LEGEND = (
    f"{UNCONFIRMED_ICON} Unconfirmed guideline: editors are still expected to "
    "follow it, but its wording has not been formally approved yet."
)
GUIDELINE = re.compile(
    r"^## +(?P<title>.+?)\n(?P<body>.*?)(?=^## |\Z)", re.MULTILINE | re.DOTALL
)
SENTENCE = re.compile(r"\{==\s*\*\*(.+?)\*\*\s*==\}", re.DOTALL)


def _walk(items, group=None):
    for item in items:
        if isinstance(item, Page):
            yield group, item
        elif getattr(item, "children", None):
            yield from _walk(item.children, item.title)


def _guidelines(page):
    with open(page.file.abs_src_path, encoding="utf-8") as f:
        source = f.read()
    for match in GUIDELINE.finditer(source):
        sentence = SENTENCE.search(match["body"])
        if sentence:
            yield (
                match["title"].strip(),
                sentence[1].strip(),
                "Unconfirmed guideline" in match["body"],
            )


def on_page_markdown(markdown, page, config, files):
    if MARKER not in markdown or page.parent is None:
        return markdown

    here = posixpath.dirname(page.file.src_uri)
    out = []
    any_unconfirmed = False
    current_group = object()
    for group, other in _walk(page.parent.children):
        if other is page:
            continue
        heading = group or other.title
        if heading != current_group:
            current_group = heading
            out += ["", f"### {heading}", "", "| Topic | Guideline |", "| --- | --- |"]
        link = posixpath.relpath(other.file.src_uri, here)
        topic = f"[**{other.title}**]({link})"
        rules = list(_guidelines(other))
        if not rules:
            out.append(f"| {topic} | *No written guideline yet* |")
        for title, sentence, unconfirmed in rules:
            anchor = slugify(title, "-")
            flag = f" {UNCONFIRMED_ICON}" if unconfirmed else ""
            any_unconfirmed |= unconfirmed
            out.append(f"| {topic} | [{title}]({link}#{anchor}): {sentence}{flag} |")
            topic = ""
    if any_unconfirmed:
        out = ["", UNCONFIRMED_LEGEND] + out
    return markdown.replace(MARKER, "\n".join(out) + "\n")
