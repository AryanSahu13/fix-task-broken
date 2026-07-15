There is an access log at /app/access.log in your working directory, in Apache combined log format. Write a script that parses it and produces a JSON summary report at /app/report.json.

Success criteria:
1. /app/report.json exists and contains valid JSON.
2. The JSON has a key "total_requests" whose integer value equals the total number of non-empty lines in /app/access.log.
3. The JSON has a key "unique_ips" whose integer value equals the number of distinct client IP addresses (the first field of each log line).
4. The JSON has a key "top_path" whose string value is the request path that appears most often among all requests in the log.