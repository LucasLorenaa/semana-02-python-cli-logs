from datetime import datetime, timezone
from logtool.analysis.aggregator import aggregate

def row(ip, status, path="/", dt="2000-10-10T10:00:00Z"):
    return {
        "ip": ip,
        "status": status,
        "path": path,
        "dt": datetime.fromisoformat(dt.replace("Z","+00:00")),
        "method": "GET",
        "size": 0,
        "referer": "-",
        "agent": "-"
    }

def test_aggregate_basic():
    rows = [row("1.1.1.1", 200), row("1.1.1.1", 404)]
    summary = aggregate(rows, suspicious_threshold=2)
    assert summary["status"]["200"] == 1
    assert summary["status"]["404"] == 1
    assert summary["top_ips"][0][0] == "1.1.1.1"
    assert summary["suspicious_ips"]["1.1.1.1"] == 2
    assert summary["errors_by_day"]["2000-10-10"] == 1
