from pathlib import Path
from typing import Iterator

def iter_lines_from_paths(paths: list[str]) -> Iterator[str]:
    for p in paths:
        path = Path(p)
        if path.is_dir():
            for file in path.rglob("*.log"):
                with file.open("r", encoding="utf-8", errors="ignore") as f:
                    for line in f:
                        yield line
        elif path.is_file():
            with path.open("r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    yield line
