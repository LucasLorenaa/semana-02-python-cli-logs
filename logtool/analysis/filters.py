from datetime import datetime
from typing import Optional, Dict, Iterator

def within_period(row: Dict, since: Optional[datetime], until: Optional[datetime]) -> bool:
    if since and row["dt"] < since:
        return False
    if until and row["dt"] > until:
        return False
    return True

def match_status(row: Dict, status: Optional[str]) -> bool:
    # status pode ser "404", "4xx", "5xx"
    if not status:
        return True
    s = str(row["status"])
    if status.endswith("xx") and len(status) == 3:
        return s.startswith(status[0])
    return s == status

def match_path(row: Dict, path_substr: Optional[str]) -> bool:
    if not path_substr:
        return True
    return path_substr in row["path"]

def apply_filters(rows: Iterator[Dict], since=None, until=None, status=None, path=None) -> Iterator[Dict]:
    for r in rows:
        if within_period(r, since, until) and match_status(r, status) and match_path(r, path):
            yield r
