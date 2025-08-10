from modelos.registro import RegistroAsistencia
from repositorios.repo_registros import RepositorioRegistros

class ServicioAsistencia:
    def __init__(self, repo_reg: RepositorioRegistros) -> None:
        self.repo_reg = repo_reg

    def procesar_registro(self, registro: RegistroAsistencia) -> int:
        if not registro.validar():
            raise ValueError("Registro inválido.")
        return self.repo_reg.guardar(registro)
