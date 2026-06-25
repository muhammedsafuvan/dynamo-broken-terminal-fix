There is an access log at /app/access.log. Analyze it and write a JSON report to
/app/report.json so it can be reviewed.

Success criteria:
1. Write /app/report.json as a JSON object with keys: total_requests (int), unique_ips (int), and top_path (string).
2. total_requests equals the number of non-empty lines in /app/access.log.
3. unique_ips equals the count of distinct client IPs (the first whitespace-delimited token on each line).
4. top_path equals the most frequently requested path in the log (from the HTTP request line).
