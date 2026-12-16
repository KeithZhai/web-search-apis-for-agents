#!/usr/bin/env python3
"""Rebuild the README tables from data/apis.json. Standard library only."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLS = [("auth", "Auth"), ("result_fields", "Result fields"), ("page_content", "Page content"),
        ("news_research", "News / research"), ("date_filters", "Date filters"), ("domain_filters", "Domain filters"),
        ("sdks", "Official SDKs"), ("mcp", "MCP server")]


def cell(c):
    return f"{c['value']} [src]({c['source']})".replace("|", "\\|")


def table(apis):
    rows = ["| API | Endpoint | " + " | ".join(h for _, h in COLS) + " | Docs |",
            "|---" * (len(COLS) + 3) + "|"]
    for a in sorted(apis, key=lambda a: a["api"].lower()):
        rows.append(f"| **{a['api']}** | {cell(a['endpoint'])} | " + " | ".join(cell(a[k]) for k, _ in COLS)
                    + f" | {a['docs']} |")
    return "\n".join(rows)


data = json.load(open(os.path.join(ROOT, "data", "apis.json")))
path = os.path.join(ROOT, "README.md")
readme = open(path).read()
block = f"<!-- table:start -->\n{table(data['apis'])}\n<!-- table:end -->"
readme = re.sub(r"<!-- table:start -->.*<!-- table:end -->", lambda _: block, readme, flags=re.S)
open(path, "w").write(readme)
print(f"{len(data['apis'])} rows")
