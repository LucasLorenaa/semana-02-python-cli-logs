from typing import Iterator, Dict
from .base import BaseLogParser

class GenericParser(BaseLogParser):
    def parse_lines(self, lines: Iterator[str]) -> Iterator[Dict]:
        for _ in lines:
            # Não implementado: formato genérico exigiria configuração de regex.
            # Mantido como placeholder para evolução.
            continue
        if False:
            yield {}
