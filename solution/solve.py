import json
import re
from collections import Counter
from pathlib import Path

input_path = Path("/app/access.log")
if not input_path.exists():
    input_path = Path(__file__).resolve().parent.parent / "environment" / "access.log"

output_path = Path("/app/report.json")
output_path.parent.mkdir(parents=True, exist_ok=True)

paths, ips, total_requests = Counter(), set(), 0
with input_path.open(encoding="utf-8") as handle:
    for raw_line in handle:
        line = raw_line.strip()
        if not line:
            continue

        total_requests += 1
        parts = line.split()
        if parts:
            ips.add(parts[0])

        match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if match:
            paths[match.group(1)] += 1

popular_pages = [
    {"path": path, "count": count}
    for path, count in sorted(paths.items(), key=lambda item: (-item[1], item[0]))
]

top_path = popular_pages[0]["path"] if popular_pages else None
report = {
    "total_requests": total_requests,
    "unique_ips": len(ips),
    "clients": sorted(ips),
    "top_path": top_path,
    "popular_pages": popular_pages,
}

output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
print(f"wrote {output_path}")
