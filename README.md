# logtool — CLI de Análise de Logs (Semana 02)

Ferramenta de linha de comando para analisar arquivos de log (Apache/Nginx/Genéricos), gerar estatísticas e exportar relatórios em CSV/JSON.

## Funcionalidades
- Ler **um ou múltiplos arquivos** de log (pasta ou arquivos).
- Parsing do formato **Combined Log** (IP, data/hora, método, caminho, status, tamanho, referer, user-agent).
- Filtros: período (`--since`, `--until`), status (`--status 5xx` ou `404`), caminho (`--path "\/api"`).
- Métricas: erros por dia (4xx/5xx), top endpoints, top IPs, distribuição de status HTTP e IPs suspeitos (limiar).
- Exportação: `--out report.csv` ou `--out report.json`.
- Saída amigável no terminal (tabelas/cores) via `rich`.

## Requisitos
```
pip install -r requirements.txt
```

## Uso
```
python -m logtool.cli analyze sample_logs --status 4xx --since 2000-10-10 --out report.csv
python -m logtool.cli analyze sample_logs --path "/api" --out report.json
python -m logtool.cli analyze sample_logs --suspicious-threshold 2
```

## Testes
```
python -m pytest -q
```

## Estrutura
```
semana-02-python-cli-logs/
├─ logtool/
│  ├─ cli.py
│  ├─ parsers/
│  │  ├─ base.py
│  │  ├─ apache.py
│  │  └─ generic.py
│  ├─ analysis/
│  │  ├─ aggregator.py
│  │  └─ filters.py
│  ├─ output/
│  │  └─ writers.py
│  └─ utils/
│     ├─ io.py
│     └─ time.py
├─ sample_logs/
│  └─ access.log
├─ tests/
│  ├─ test_parser_apache.py
│  └─ test_aggregator.py
├─ requirements.txt
└─ README.md
```

## Critérios de Aceite
- CLI com subcomandos claros (`analyze`).
- Arquitetura em camadas.
- Parsing robusto (tamanho `-`, linhas inválidas ignoradas).
- Filtros funcionais.
- Testes básicos para parser e agregações.
- README com instruções e exemplos.

## Observações
- O parser atual cobre **Combined Log**. Para Nginx em formatos diferentes, adicione um novo parser em `parsers/nginx.py`.
