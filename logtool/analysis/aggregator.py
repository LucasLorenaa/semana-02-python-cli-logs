from collections import Counter, defaultdict
from typing import Dict, Iterable

def aggregate(rows: Iterable[Dict], suspicious_threshold: int = 100) -> Dict:
    status_counter = Counter()
    endpoints = Counter()
    ips = Counter()
    errors_by_day = defaultdict(int)  # {YYYY-MM-DD: count}

    total = 0
    for r in rows:
        total += 1
        status_counter[str(r["status"])] += 1
        endpoints[r["path"]] += 1
        ips[r["ip"]] += 1
        if 400 <= r["status"] < 600:
            day = r["dt"].date().isoformat()
            errors_by_day[day] += 1

    suspicious_ips = {ip: c for ip, c in ips.items() if c >= suspicious_threshold}

    return {
        "status": dict(status_counter),
        "top_endpoints": endpoints.most_common(10),
        "top_ips": ips.most_common(10),
        "errors_by_day": dict(errors_by_day),
        "suspicious_ips": suspicious_ips,
        "total_lines": total,
    }
