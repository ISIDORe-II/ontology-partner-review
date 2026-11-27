"""Render the approved Markdown for Pages. Keep one editable source."""
from html import escape
from pathlib import Path
import sys

import markdown


def render(source):
    heading = source.splitlines()[0]
    if not heading.startswith("# "):
        raise ValueError("The summary must start with a page title")
    content = markdown.markdown(source, extensions=["tables"], output_format="html")
    return """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>""" + escape(heading[2:]) + """ | ISIDORe II</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#17324d;background:white;font:1.05rem/1.55 system-ui,sans-serif}
main,nav{max-width:72rem;margin:auto;padding:1rem clamp(1rem,4vw,3rem)}
nav{border-bottom:1px solid #c8d5d7}a{color:#126450}h1,h2{line-height:1.2}h2{margin-top:2em}
table{width:100%;border-collapse:collapse}th,td{border-bottom:1px solid #cedada;padding:.6rem;text-align:left;vertical-align:top}
th{background:#eaf3ef}td:first-child{white-space:nowrap}td:nth-child(2){width:34%}code{overflow-wrap:anywhere;font-size:.91em}
@media(max-width:40rem){th,td{padding:.4rem .25rem;font-size:.92rem}td:nth-child(2){width:30%}}
</style><body><nav aria-label="Site"><a href="../../../">ISIDORe II partner reviews</a></nav><main>
""" + content + "\n</main></body></html>\n"


if __name__ == "__main__":
    source, destination = map(Path, sys.argv[1:])
    destination.write_text(render(source.read_text(encoding="utf-8")), encoding="utf-8")
