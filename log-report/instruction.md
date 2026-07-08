There is an Apache-style access log at /app/access.log. Write a JSON report to /app/report.json that summarizes the traffic in that log.

The report must be a JSON object with these fields:

- total_requests: an integer equal to the number of non-empty request lines in /app/access.log
- unique_ips: an integer equal to the number of distinct client IP addresses, using the first whitespace-separated field of each request line
- top_path: a string equal to the request path that appears most often in the HTTP request line, such as /index.html

Success criteria:

1. /app/report.json exists, is valid JSON, and contains exactly these keys and types: total_requests integer, unique_ips integer, top_path string.
2. total_requests is computed from the number of non-empty request lines in /app/access.log.
3. unique_ips is computed from the distinct client IP addresses in /app/access.log.
4. top_path is computed from the most frequently requested path in /app/access.log.
