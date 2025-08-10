from datetime import date
from .registro import RegistroAsistencia
from .exportable import Exportable
from .notificable import Notificable

class Presente(RegistroAsistencia, Exportable, Notificable):
    def __init__(self, alumno_id: int, fecha: date) -> None:
        super().__init__(alumno_id, fecha)

    def validar(self) -> bool:
        return isinstance(self.fecha, date)

    def resumen_texto(self) -> str:
        return f"[PRESENTE] alumno={self.alumno_id} fecha={self.fecha.isoformat()}"

    def generar_mensaje(self, nombre_alumno: str) -> str:
        return f"✅ {nombre_alumno} asistió el día {self.fecha.isoformat()}."
