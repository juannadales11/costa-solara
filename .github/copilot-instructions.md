# Costa Solara - instrucciones compartidas para Copilot

## Alcance

Trabaja sobre el repositorio `albertofutbol45/costa-solara` como colaborador del equipo.
Mantén la compatibilidad con el lanzador local `./ViceCity` y con los recursos locales.
No uses URLs externas en tiempo de ejecución ni descargues recursos comerciales.

## Rama y cambios

- No hagas commits directos en `main`.
- Usa una rama `feat/`, `fix/`, `perf/`, `assets/`, `test/`, `refactor/` o `docs/`.
- Conserva cambios locales ajenos y no ejecutes `git reset --hard`, `git clean`, force-push ni operaciones destructivas.
- Actualiza únicamente los archivos necesarios para la tarea y el progreso relacionado.
- Crea un commit individual por cada actualización funcional terminada y comprobada.

## Validacion obligatoria

- Ejecuta `python3 scripts/check_project.py`.
- Ejecuta las pruebas JavaScript, Python o visuales que correspondan.
- Actualiza `PROGRESO.md` con lo implementado, las pruebas y lo pendiente.
- No abras ni completes un pull request con comprobaciones fallidas.

## Arquitectura

- Mantén `index.html` funcional mientras se extrae código a módulos bajo `src/core`, `src/world`, `src/player`,
  `src/vehicles`, `src/ai`, `src/missions`, `src/systems` y `src/ui`.
- Reutiliza `EventBus`, `GameState` y `SaveSystem`.
- Evita reescrituras masivas; migra una responsabilidad completa cada vez.
- No dupliques clases o sistemas que ya tengan una implementación funcional.

## Calidad y seguridad

- No incluyas credenciales, perfiles de navegador, partidas locales ni archivos temporales.
- Conserva licencias y procedencias en `ASSET_SOURCES.txt` para cada recurso nuevo.
- No uses apuestas ni combate con armas como mecánicas nuevas.
- Detecta estados corruptos y entradas inválidas sin permitir que detengan el juego.
- Evita crear objetos cada frame, temporizadores acumulados y fugas de eventos.

## Handoff de issues

Cuando una tarea llegue mediante un issue o un comentario de equipo:

1. Confirma el alcance y los criterios de aceptación.
2. Crea o usa una rama corta vinculada al issue.
3. Implementa cambios mínimos y medibles.
4. Ejecuta la validación correspondiente.
5. Actualiza el issue o pull request con cambios, pruebas y bloqueos reales.
