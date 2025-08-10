from modelos.notificable import Notificable
from repositorios.repo_alumnos import RepositorioAlumnos

class ServicioNotificacion:
    def __init__(self, repo_alumnos: RepositorioAlumnos) -> None:
        self.repo_alumnos = repo_alumnos

    def notificar(self, registro: Notificable, alumno_id: int) -> None:
        nombre = self.repo_alumnos.obtener_nombre(alumno_id) or f"Alumno {alumno_id}"
        contactos = self.repo_alumnos.obtener_contactos(alumno_id)
        mensaje = registro.generar_mensaje(nombre)
        for c in contactos:
            print(f"Enviando a {c}: {mensaje}")
