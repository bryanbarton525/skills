#!/usr/bin/env python3
"""Capture selected text files before editing, then render an offline HTML review."""
import argparse
import difflib
import html
import json
import os
from pathlib import Path
import webbrowser


def read(name):
    path = Path(name).resolve()
    if not path.is_relative_to(Path.cwd()):
        raise SystemExit(f"Outside working directory: {name}")
    return path.read_text(encoding="utf-8") if path.exists() else None


def render(files):
    parts = []
    for name, old in files.items():
        new = read(name)
        if old == new:
            continue
        state = "Added" if old is None else "Removed" if new is None else "Changed"
        parts.append(f"<section><h2>{state} · {html.escape(name)}</h2><pre>")
        before = (old or "").splitlines(True)
        after = (new or "").splitlines(True)
        for line in list(difflib.unified_diff(before, after, n=4))[2:]:
            style = {"+": "add", "-": "del", "@": "range"}.get(line[0], "")
            text = html.escape(line.rstrip("\n"))
            if not line.endswith("\n"):
                text += "  ⟨no final newline⟩"
            parts.append(f'<span class="{style}">{text}</span>')
        parts.append("</pre></section>")
    if not parts:
        raise SystemExit("No changes to the selected files")
    return """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">
<title>Design changes</title><style>
body{font:16px system-ui;color:#182941;background:#f4f6fa;margin:4vw auto;width:min(92%,1100px)}
section{background:white;border:1px solid #cbd6e2;border-radius:10px;margin:24px 0;overflow:hidden}
h2{font-size:16px;padding:0 16px;overflow-wrap:anywhere}pre{font:14px/1.55 monospace;margin:0}
span{display:block;white-space:pre-wrap;overflow-wrap:anywhere;padding:2px 16px}
.add{background:#d8f7e6;color:#09583d}.del{background:#ffe1df;color:#8f2121}
.range{background:#e9effb;color:#345b90}</style><h1>Design changes</h1>
<p>Compared with the local snapshot taken before editing. Green lines (+) were added.
Red lines (−) were removed.</p>""" + "".join(parts) + "</html>"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="private, per-review scratch directory")
    parser.add_argument("files", nargs="*", help="snapshot these paths, omit to render")
    parser.add_argument("--open", action="store_true", help="open the generated page")
    args = parser.parse_args()
    os.umask(0o077)
    args.directory.mkdir(parents=True, exist_ok=True)
    snapshot = args.directory / "before.json"
    if args.files:
        content = {name: read(name) for name in args.files}
        with snapshot.open("x", encoding="utf-8") as out:
            json.dump({"root": str(Path.cwd()), "files": content}, out)
        return
    saved = json.loads(snapshot.read_text(encoding="utf-8"))
    if saved["root"] != str(Path.cwd()):
        raise SystemExit("Render from the original working directory")
    page = args.directory.resolve() / "review.html"
    output = render(saved["files"])
    with page.open("x", encoding="utf-8") as out:
        out.write(output)
    print(page.as_uri(), flush=True)
    if args.open and not webbrowser.open_new_tab(page.as_uri()):
        raise SystemExit("No browser opened. Share the local page link.")


if __name__ == "__main__":
    main()
