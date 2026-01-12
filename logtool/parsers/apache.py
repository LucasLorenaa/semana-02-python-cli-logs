import re
from datetime import datetime
from typing import Iterator, Dict

from .base import BaseLogParser

# Combined Log:
# 127.0.0.1 - - [10/Oct/2000:13:55:36 -0700] "GET /apache_pb.gif HTTP/1.0" 200 2326 "http://example.com/start.html" "Mozilla/5.0"
COMBINED_RE = re.compile(
    r'(?P<ip>\S+)\s+\S+\s+\S+\s+\[(?P<time>.*?)\]\s+'
    r'"(?P<method>\S+)\s(?P<path>[^"]*?)\s(?P<protocol>[^"]*?)"\s'
    r'(?P<status>\d{3})\s(?P<size>\S+)\s'
    r'"(?P<referer>[^"]*)"\s"(?P<agent>[^"]*)"'
)

def parse_apache_time(s: str) -> datetime:
    return datetime.strptime(s, "%d/%b/%Y:%H:%M:%S %z")

class ApacheCombinedParser(BaseLogParser):
    def parse_lines(self, lines: Iterator[str]) -> Iterator[Dict]:
        for line in lines:
            m = COMBINED_RE.match(line)
            if not m:
                continue
            g = m.groupdict()
            size = 0 if g["size"] == "-" else int(g["size"])
            try:
                dt = parse_apache_time(g["time"])
            except Exception:
                continue
            yield {
                "ip": g["ip"],
                "dt": dt,
                "method": g["method"],
                "path": g["path"],
                "status": int(g["status"]),
                "size": size,
                "referer": g["referer"],
                "agent": g["agent"],
            }
