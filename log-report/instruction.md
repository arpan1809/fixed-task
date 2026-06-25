An Apache-style access log is available at `/app/access.log`. Parse it and write a JSON summary report to `/app/report.json`.

The report must be a JSON object with exactly these keys:

1. `total_requests` — integer count of non-empty log lines in the access log.
2. `unique_ips` — integer count of distinct client IP addresses (the first field on each line).
3. `top_path` — string path with the highest request count (the path from the HTTP request line; break ties by choosing any one of the tied paths).

Success criteria:

1. `/app/report.json` exists and contains valid JSON.
2. `total_requests` equals the number of non-empty lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IPs in the log.
4. `top_path` equals the most frequently requested path in the log.
