from typing import Dict, List, Optional

class RepositorioAlumnos:
    def __init__(self) -> None:
        self._alumnos: Dict[int, Dict[str, object]] = {}

    def agregar(self, alumno_id: int, nombre: str, contactos: List[str]) -> None:
        self._alumnos[alumno_id] = {"nombre": nombre, "contactos": contactos}

    def obtener_nombre(self, alumno_id: int) -> Optional[str]:
        info = self._alumnos.get(alumno_id)
        return info["nombre"] if info else None

    def obtener_contactos(self, alumno_id: int) -> List[str]:
        info = self._alumnos.get(alumno_id, {})
        return list(info.get("contactos", []))
