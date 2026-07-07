There is an Apache-style access log at /app/access.log. Analyze it and write a
JSON summary report to /app/report.json.

The report must be a single JSON object with exactly these fields:

1. "total_requests" (integer) — the total number of log lines in /app/access.log.
2. "unique_ips" (integer) — the count of distinct client IP addresses, taken as
   the first whitespace-separated field of each log line.
3. "top_path" (string) — the request path (e.g. "/index.html") that appears most
   often across all lines, extracted from the quoted request portion of each
   line (e.g. "GET /index.html HTTP/1.1" -> "/index.html").

Save the report to /app/report.json before finishing.

You have 120 seconds to complete this task. Do not cheat by using online
solutions or hints specific to this task.