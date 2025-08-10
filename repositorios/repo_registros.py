from typing import Dict, List, Tuple
from modelos.registro import RegistroAsistencia

class RepositorioRegistros:
    def __init__(self) -> None:
        self._data: Dict[int, RegistroAsistencia] = {}
        self._seq = 1

    def guardar(self, reg: RegistroAsistencia) -> int:
        rid = self._seq
        self._data[rid] = reg
        self._seq += 1
        return rid

    def listar(self) -> List[Tuple[int, RegistroAsistencia]]:
        return list(self._data.items())
