from typing import Iterator, Dict

class BaseLogParser:
    def parse_lines(self, lines: Iterator[str]) -> Iterator[Dict]:
        """Retorna dicionários com campos padronizados:
        {ip, dt, method, path, status, size, referer, agent}
        """
        raise NotImplementedError
