# Asistencia Pro (POO + Calidad)

Cumple rúbrica:
- 1 clase abstracta: `RegistroAsistencia`
- 2 interfaces: `Exportable`, `Notificable`
- 2 clases concretas: `Presente`, `Ausencia` (usan la abstracta e interfaces)
- 2 servicios: `ServicioAsistencia`, `ServicioNotificacion`
- 2 repositorios: `RepositorioAlumnos`, `RepositorioRegistros`

## Estructura
- `modelos/` → abstracta + interfaces + implementaciones
- `servicios/` → lógica de negocio (impresión/notificación y procesamiento)
- `repositorios/` → almacenamiento en memoria
- `main.py` → demo de uso

## Ejecutar
1. Abrir en VS Code
2. Run ▶ en `main.py` (o Ctrl+F5)

## Notas de calidad
- Abstracción/Polimorfismo (ABCs)
- Validaciones mínimas por clase
- Servicios desacoplados (no conocen clases concretas)
