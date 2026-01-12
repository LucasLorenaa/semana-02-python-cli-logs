import typer
from rich.console import Console
from .parsers.apache import ApacheCombinedParser
from .analysis.filters import apply_filters
from .analysis.aggregator import aggregate
from .output.writers import print_summary, export_summary
from .utils.io import iter_lines_from_paths
from .utils.time import parse_isots

app = typer.Typer(help="Ferramenta de análise de logs (Apache/Nginx/Genéricos)")
console = Console()

@app.command()
def analyze(
    paths: list[str] = typer.Argument(..., help="Arquivos ou pastas de logs"),
    since: str = typer.Option(None, help="Início (YYYY-MM-DD ou YYYY-MM-DDTHH:MM:SS)"),
    until: str = typer.Option(None, help="Fim (YYYY-MM-DD ou YYYY-MM-DDTHH:MM:SS)"),
    status: str = typer.Option(None, help='Filtro de status (ex.: "404", "4xx", "5xx")'),
    path: str = typer.Option(None, help='Substring de caminho (ex.: "/api")'),
    suspicious_threshold: int = typer.Option(100, help="Limiar p/ IP suspeito"),
    out: str = typer.Option(None, help="Arquivo de saída (.json ou .csv)")
):
    """Analisa logs e imprime resumo no terminal; opcionalmente exporta CSV/JSON."""
    try:
        since_dt = parse_isots(since)
        until_dt = parse_isots(until)
    except ValueError as e:
        typer.secho(str(e), fg=typer.colors.RED)
        raise typer.Exit(code=1)

    parser = ApacheCombinedParser()
    lines = iter_lines_from_paths(paths)
    parsed = parser.parse_lines(lines)
    filtered = apply_filters(parsed, since=since_dt, until=until_dt, status=status, path=path)
    summary = aggregate(filtered, suspicious_threshold=suspicious_threshold)

    print_summary(summary)
    if out:
        export_summary(summary, out)
        console.print(f"[green]Relatório exportado para[/green] {out}")

if __name__ == "__main__":
    app()
