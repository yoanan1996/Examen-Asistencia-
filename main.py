from datetime import date
from modelos.presente import Presente
from modelos.ausencia import Ausencia
from repositorios.repo_alumnos import RepositorioAlumnos
from repositorios.repo_registros import RepositorioRegistros
from servicios.servicio_asistencia import ServicioAsistencia
from servicios.servicio_notificacion import ServicioNotificacion

if __name__ == "__main__":
    # Repositorios
    repo_alumnos = RepositorioAlumnos()
    repo_registros = RepositorioRegistros()

    # Carga inicial
    repo_alumnos.agregar(1, "Ana López", ["madre_ana@example.com", "555-1111"])
    repo_alumnos.agregar(2, "Carlos Pérez", ["padre_carlos@example.com"])

    # Servicios
    srv_asistencia = ServicioAsistencia(repo_registros)
    srv_notif = ServicioNotificacion(repo_alumnos)

    # Registros (usan la abstracta y ambas interfaces)
    r1 = Presente(alumno_id=1, fecha=date.today())
    r2 = Ausencia(alumno_id=2, fecha=date.today(), motivo="Enfermedad")

    # Procesar + notificar
    id1 = srv_asistencia.procesar_registro(r1)
    srv_notif.notificar(r1, alumno_id=1)

    id2 = srv_asistencia.procesar_registro(r2)
    srv_notif.notificar(r2, alumno_id=2)

    print("\n== Registros guardados ==")
    for rid, reg in repo_registros.listar():
        print(f"({rid}) {reg.resumen_texto()}")
