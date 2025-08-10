from datetime import date
from .registro import RegistroAsistencia
from .exportable import Exportable
from .notificable import Notificable

class Ausencia(RegistroAsistencia, Exportable, Notificable):
    def __init__(self, alumno_id: int, fecha: date, motivo: str = "No especificado") -> None:
        super().__init__(alumno_id, fecha)
        self.motivo = motivo

    def validar(self) -> bool:
        return isinstance(self.fecha, date)

    def resumen_texto(self) -> str:
        return f"[AUSENCIA] alumno={self.alumno_id} fecha={self.fecha.isoformat()} motivo={self.motivo}"

    def generar_mensaje(self, nombre_alumno: str) -> str:
        return f"⚠️ {nombre_alumno} faltó el {self.fecha.isoformat()}. Motivo: {self.motivo}."
