import json
import csv
from typing import Dict
from rich.console import Console
from rich.table import Table

console = Console()

def print_summary(summary: Dict):
    console.rule("[bold]Resumo da Análise[/bold]")
    table = Table(title="Status HTTP")
    table.add_column("Status", style="cyan")
    table.add_column("Hits", style="magenta")
    for s, count in summary["status"].items():
        table.add_row(s, str(count))
    console.print(table)

    top_ep = Table(title="Top Endpoints")
    top_ep.add_column("Path", style="green")
    top_ep.add_column("Hits", style="magenta")
    for path, c in summary["top_endpoints"]:
        top_ep.add_row(path, str(c))
    console.print(top_ep)

    top_ip = Table(title="Top IPs")
    top_ip.add_column("IP", style="yellow")
    top_ip.add_column("Hits", style="magenta")
    for ip, c in summary["top_ips"]:
        top_ip.add_row(ip, str(c))
    console.print(top_ip)

    if summary["suspicious_ips"]:
        susp = Table(title="IPs suspeitos (limiar atingido)")
        susp.add_column("IP")
        susp.add_column("Hits")
        for ip, c in summary["suspicious_ips"].items():
            susp.add_row(ip, str(c))
        console.print(susp)

    if summary["errors_by_day"]:
        errs = Table(title="Erros por dia (4xx/5xx)")
        errs.add_column("Dia")
        errs.add_column("Erros")
        for day, c in sorted(summary["errors_by_day"].items()):
            errs.add_row(day, str(c))
        console.print(errs)


def export_summary(summary: Dict, outfile: str):
    if outfile.lower().endswith(".json"):
        with open(outfile, "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)
    else:
        # CSV com seções lógicas
        with open(outfile, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["secao", "campo", "valor"])
            w.writerow(["meta", "total_lines", summary["total_lines"]])
            for s, c in summary["status"].items():
                w.writerow(["status", s, c])
            for path, c in summary["top_endpoints"]:
                w.writerow(["top_endpoints", path, c])
            for ip, c in summary["top_ips"]:
                w.writerow(["top_ips", ip, c])
            for day, c in summary["errors_by_day"].items():
                w.writerow(["errors_by_day", day, c])
            for ip, c in summary["suspicious_ips"].items():
                w.writerow(["suspicious_ips", ip, c])
