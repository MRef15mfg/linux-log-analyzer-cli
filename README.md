# Linux Server Log Analyzer CLI

A zero-dependency Python command-line tool for parsing web server access logs, summarizing HTTP status codes, and identifying top 4xx/5xx endpoints.

## Usage
```bash
python analyzer.py /var/log/nginx/access.log --csv summary.csv