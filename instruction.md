A web server access log is saved at /app/access.log, one request per line in the
Apache access-log format. Read it and write a summary to /app/report.json. Leave
/app/access.log unchanged and create no other files.

/app/report.json must be a single JSON object. Your result is correct when:

1. /app/report.json exists and parses as one JSON object.
2. "total_requests" is an integer equal to the number of non-blank request lines in /app/access.log.
3. "unique_ips" is an integer equal to the number of distinct client IP addresses, where each line's client IP is its first whitespace-separated field.
4. "top_path" is a string equal to the requested path (the path from the HTTP request line, e.g. "/index.html") that appears in the greatest number of requests.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
