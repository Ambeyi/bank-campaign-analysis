"""Render the monthly ranking CSV as a slope chart."""
import csv
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parent / "results"
with (root / "months.csv").open(encoding="utf-8") as stream:
    rows = list(csv.DictReader(stream))
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 460">',
       '<title>Response rate rank versus subscription count rank</title>',
       '<rect width="620" height="460" fill="#f8fafc"/>',
       '<g font-family="sans-serif" font-size="15" fill="#15314a">',
       '<text x="45" y="32" font-weight="bold">Response rate</text>',
       '<text x="575" y="32" text-anchor="end" font-weight="bold">Subscriptions</text>']
if len(rows) != 12 or any(len({r[k] for r in rows}) != 12 for k in ("rate_rank", "volume_rank")):
    raise ValueError("Chart expects 12 uniquely ranked months")
for r in sorted(rows, key=lambda x: x["month"] in ("mar", "may")):
    name = escape(r["month"].title())
    colour = {"Mar": "#006b62", "May": "#b74018"}.get(name, "#a3b4c5")
    y, z = [36 + 32 * int(r[k]) for k in ("rate_rank", "volume_rank")]
    rate = float(r["response_rate"])
    count = int(r["subscriptions"])
    svg.extend([f'<path d="M170 {y} L450 {z}" stroke="{colour}" stroke-width="2.5"/>',
                f'<text x="158" y="{y+5}" text-anchor="end">{name}  {rate:.2%}</text>',
                f'<text x="462" y="{z+5}">{name}  {count}</text>'])
svg.append("</g></svg>")
(root / "ranks.svg").write_text(chr(10).join(svg), encoding="utf-8")
