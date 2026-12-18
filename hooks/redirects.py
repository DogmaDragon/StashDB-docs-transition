"""Write redirect pages for the old Jekyll site's addresses listed in redirects.yml.

Unlike the mkdocs-redirects plugin, an old page can send each of its anchors to
a different place: the old overview pages summarised several guidelines that now
live on different pages.
"""

import json
import logging
import os
import posixpath

import yaml

log = logging.getLogger("mkdocs.hooks.redirects")

DATA = os.path.join(os.path.dirname(__file__), os.pardir, "redirects.yml")
PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Redirecting...</title>
<link rel="canonical" href="{default}">
<script>
var anchors = {anchors};
var fallback = {fallback};
var hash = location.hash.slice(1);
location.replace(anchors[hash] || (hash && fallback.indexOf("#") < 0 ? fallback + "#" + hash : fallback));
</script>
<meta http-equiv="refresh" content="0; url={default}">
</head>
<body><a href="{default}">This page has moved.</a></body>
</html>
"""

_files = None


def on_files(files, config):
    global _files
    _files = files
    return files


def _resolve(target, here, site_dir):
    """Return the relative URL for "page.md#anchor" seen from directory `here`."""
    path, _, anchor = target.partition("#")
    file = _files.get_file_from_path(path)
    if file is None:
        log.warning("redirects.yml: %s points to a page that does not exist", target)
        return None
    if anchor:
        with open(os.path.join(site_dir, file.dest_uri), encoding="utf-8") as f:
            if f'id="{anchor}"' not in f.read():
                log.warning("redirects.yml: %s points to a heading that does not exist", target)
    url = posixpath.relpath(file.url or ".", here) + "/"
    return url + ("#" + anchor if anchor else "")


def on_post_build(config):
    with open(DATA, encoding="utf-8") as f:
        redirects = yaml.safe_load(f)
    site_dir = config["site_dir"]
    for old, entry in redirects.items():
        here = old.strip("/")
        dest = os.path.join(site_dir, here, "index.html")
        if os.path.exists(dest):
            log.warning("redirects.yml: %s would overwrite an existing page", old)
            continue
        default = _resolve(entry["to"], here, site_dir)
        anchors = {
            name: url
            for name, target in (entry.get("anchors") or {}).items()
            if (url := _resolve(target, here, site_dir))
        }
        if default is None:
            continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(
                PAGE.format(
                    default=default,
                    fallback=json.dumps(default),
                    anchors=json.dumps(anchors, indent=1),
                )
            )
