# Progreso y auditoria

## Estado

Fase 0: auditoria completada.
Fase 1: escena inicial de una calle implementada con texturas PBR 2K, HDRI diurno 2K, mobiliario CC0 en GLB optimizado, tres peatones, tres coches de trafico y un coche conducible con interior. El protagonista usa un esqueleto procedural con clips de quieto, caminar, correr, saltar y transiciones para entrar/salir del coche. El audio ambiente de viento y aves se sintetiza en el navegador.

Pendiente: comprobacion visual en Firefox con WebGL disponible. El protagonista y los coches siguen siendo modelos procedurales originales; no se ha integrado un FBX de Mixamo ni un coche externo.

Preparacion de colaboracion: se anadieron pautas de contribucion, plantillas de Issues/PR, GitHub Actions y `scripts/check_project.py`. El repositorio local esta en `main`; la licencia MIT del codigo original y la visibilidad privada estan decididas. El remoto esta pendiente del identificador exacto de la cuenta u organizacion.

## Tecnologia detectada

- Tres y WebGL por Three.js 0.170.0 incluido localmente.
- JavaScript ES modules dentro de `index.html`.
- Lanzador local en Python 3 con servidor HTTP en `127.0.0.1`.
- Chromium y Firefox detectados, sin WebGL disponible en el entorno actual.
- IndexedDB para partidas y perfil local del navegador.

## Lectura revisada

- `ESPECIFICACION.md`
- `ARQUITECTURA.md`
- `PROMPTS.md`
- `copilot-instructions.md`
- `README.md`
- `index.html`
- `ViceCity`

## Hallazgos de fase cero

### Criticos

1. El arranque no habilita el juego si WebGL falla. El bloqueo esta detectado y mostrado, pero no existe una alternativa jugable ni un procedimiento automatizado para comprobar aceleracion antes de iniciar.
2. `bucle()` sigue avanzando clima, fisica de las decoraciones y algunos temporizadores aunque `estaJugando` sea falso. Pausa, mapa, interiores y otros paneles no tienen una pausa completa uniforme.
3. La salida del coche coloca al jugador en `(posicion.x + 2, 0, posicion.z)` sin comprobar edificios ni que el punto sea seguro. Puede quedar dentro de una pared, como ya exige prevenirlo la arquitectura.
4. `cargarPartida()` confia en `datos.posicion.x`, `datos.posicion.y` y `datos.posicion.z` sin validacion completa. Un registro antiguo o corrupto puede causar `NaN`, una posicion invalida o fallos al cargar.
5. `guardarPartida()` no comprueba que exista `idPartida` ni que el resultado de IndexedDB sea correcto. Puede guardar silenciosamente bajo un identificador nulo si se ejecuta desde estados inconsistentes.

### Altos

1. El personaje se acelera suavemente, pero su salto puede llegar a atravesar una geometria poco representada por colisiones solo basadas en edificios. Falta validar solidez encima y un modelo de suelo robusto.
2. La camara del personaje prueba manualmente edificios en una trayectoria de rayos, pero no contempla colisiones con puertas, vehiculos ni otros elementos dinamicos.
3. El coche usa una fisica propia con colisiones por eje y subpasos. Es funcional como base arcade, pero aun no tiene masa real, suspensiones, freno de mano, derrape con curvatura independiente ni recolocacion.
4. El trafico solo sigue lineas rectas y reaparece al salir del mapa. No cumple semaforos, distancia de seguridad, rutas ni carriles diferenciados.
5. Los peatones caminan por ejes y cambian de direccion al tocar edificios, pero no tienen aceras seguras, estados de espera ni rutas.
6. Las misiones son aleatorias y no siguen la historia ni estados definidos de disponible, activa, completada y fallida con reintento.
7. La IA del coche policial modifica `angulo` y `velocidad` directamente, sin reutilizar la mecanica nueva del vehiculo y sin detectar muros.
8. La economia, el inventario, el casino y el comercio estan distribuidos en pantallas y clases grandes. Aunque funcionan, aumenta el riesgo de estados divergentes.
9. El motor de audio crea osciladores y ruido frecuentemente. El motor segun velocidad puede acumular trabajos en sonido y no tiene volumen maestro ni ganancia persistente.
10. El bucle solicita un raf durante menu y pausa. Esto mantiene procesamiento innecesario y hace menos clara la separacion entre estados.

### Rendimiento y calidad

1. Hay una comprobacion automatica de sintaxis e integridad de archivos, pero aun no hay pruebas de jugabilidad, fisica o comportamiento.
2. `adaptarCalidad(this.frames)` recibe un contador de FPS, pero no incluye mediciones de tiempo de frame ni un perfil historico.
3. Hay construcciones de `THREE.Vector3`, objetos de pantalla y listas de edificios en fotogramas sensibles.
4. Peatones y trafico se crean sin object pooling real. Solo el trafico reaparece al salir de los limites.
5. La clase `Juego` concentra inicializacion, UI, colisiones, NPC, misiones, comercio, clima y renderizado.
6. Varias superficies usan `innerHTML` generado con datos principalmente internos. Los datos de guardado se muestran sin escapar en la pantalla de partidas.

### Guardado

1. No existe version de datos dentro de `GameState`.
2. No hay migracion entre versiones de IndexedDB o datos.
3. No se comprueba integridad de dinero, vida, armadura, energia, posicion, inventario ni personaje.
4. No se restauran vehiculo activo, policia, clima, mission actual ni interior.
5. La partida nueva crea una posicion en `8.15, 0, 8.15`, pero no es igual al punto inicial declarado en algunas rutas.

## Cumplimiento parcial de especificacion

- Movimiento a pie: implementado parcialmente.
- Camera tercera persona: implementada, con colision basica.
- Vehiculos: entrada, salida y conduccion basicas implementadas.
- Peatones: paseo y huida basicos implementados.
- Trafico: rectilineo y reaparecido, sin semaforos ni rutas.
- Misiones: sistema aleatorio sin la Primera entrega oficial.
- Interfaz: vida, dinero, pausa, mapa, minimapa y controles existen.
- Guardado: IndexedDB existe, pero falta validacion y versionado.
- Audio: efectos procedurales existen, faltan ambiente, pasos y volumen separado.
- WebGL: detecta fallo con un aviso claro.

## Riesgos conocidos del entorno

- Chrome Snap y Firefox han mostrado errores de contexto WebGL en este equipo.
- Chromium puede mostrar errores SSL de servicios internos aunque el juego se sirve localmente.
- Sin WebGL no puede ejecutarse la prueba visual ni la partida 3D.
- El servidor local fue probado sirviendo `index.html`, Three.js y una textura PBR.
- `python3 scripts/check_project.py` comprueba la sintaxis JavaScript/Python y las cabeceras de los recursos principales; no sustituye pruebas de navegador ni validacion visual.

## Plan recomendado por fases

1. Stabilizar arranque y estados de pausa.
2. Completar personaje: aceleracion, salto, obstaculos y estados.
3. Endurecer camara: mejor sensacion de orbita y evitar objetos dinamicos.
4. Consolidar barrio y colisiones basicas.
5. Completar vehiculos: entrada casi parada, salida segura, freno de mano y recolocacion.
6. Implementar pooling de peatones y trafico con rutas.
7. Implementar estados de misiones y "Primer reparto".
8. Versionar guardado y separar ajustes y persistencia.
9. Audio separado por canales y optimizacion medida.
10. Preparar ejecutable y prueba final fuera del editor.

## Pruebas de aceptacion pendientes

- Arranque sin errores con WebGL habilitado.
- Pausa real que detenga fisica, IA, clima y temporizadores.
- Diez entradas y salidas sin que el jugador quede atrapado.
- Guardar, cerrar y cargar sin perdida ni corrupcion.
- Mision ganable y repetible.
- Mision fallada y reintentada.
- Cinco minutos de trafico sin bloqueos permanentes.
- Medicion de 60 FPS en el hardware del usuario.
- WebGL desactivado con diagnostico comprensible.

## Siguiente accion

Validar la escena en Firefox con aceleracion WebGL y ajustar escala/posicion del mobiliario tras inspeccion visual. Despues, preparar un personaje externo riggeado solo si se obtiene una descarga y licencia verificables.

## Fase 1 — estabilidad inicial

- Creada rama de trabajo `feat/modernizacion-costa-solara`.
- La pausa detiene el bucle activo de fisica, IA, clima, misiones y temporizadores de juego; el render y el contador de FPS siguen respondiendo.
- Escape puede reanudar el menu de pausa desde la pantalla correctamente.
- La salida de vehiculos exige que el coche esté detenido y busca un lado sin edificacion ni otro vehiculo cercano.
- IndexedDB incorpora versionado del registro de partida y una migración compatible con registros legacy.
- La carga normaliza campos, listas, numericos, colores y posición antes de restaurarlos.
- Posiciones corruptas o fuera de límites usan valores seguros.
- Guardado manual y automático comprueban el identificador y la confirmación de IndexedDB.
- Añadida comprobación automatica de los contratos críticos de la fase 1.

Pendiente:
- Auditoria visual y pruebas de navegador con WebGL.
- Separar la arquitectura en modulos sin reescribir funcionalidad.
- Completar colisiones dinámicas, migraciones y pruebas automatizadas de la interfaz.

## Fase 2 — refactorización modular inicial

- Extraidos `EventBus`, `GameState` y `SaveSystem` fuera de `index.html`.
- Añadida estructura base `src/core/` y `src/systems/`.
- `index.html` importa los módulos locales y ya no define las tres clases duplicadas.
- La comprobación de proyecto valida sintaxis de los módulos extraídos.
- Conservada la compatibilidad de guardados, pausas y salida segura implementadas en la Fase 1.

Validación:
- `python3 scripts/check_project.py`: pasa.
- Validación visual pendiente: Chromium terminó sin contexto gráfico disponible durante el arranque.

Pendiente:
- Extraer progresivamente `Mundo`, `Jugador`, `Vehiculo`, `UIManager` y sistemas adicionales.
- Añadir pruebas unitarias ejecutables para estado y guardado.
- Continuar con perfiles gráficos, dinámicos y monitorización de rendimiento.

## Colaboración compartida

- Añadidas instrucciones globales para Copilot en `.github/copilot-instructions.md`.
- CONTRIBUTING documenta el handoff mediante issues y pull requests.
- Copilot puede seguir el flujo de ramas, validación y revisión compartido.
- La integración automática en GitHub requiere que el administrador habilite Copilot coding agent y el push
  remoto necesita credenciales HTTPS o SSH. Esta sesión no dispone de credenciales GitHub ni de GitHub CLI.

## Fase 3 — perfiles gráficos iniciales

- Añadidos perfiles bajo, medio, alto y ultra con ratio de resolución, sombra y bloom configurables.
- El adaptador histórico ajusta perfiles por medias de FPS y evita cambios constantes.
- La tecla `P` recorre automático, bajo, medio, alto y ultra.
- La preferencia gráfica manual se persiste en `localStorage`; el modo automático se puede volver a activar.
- El estado actual se muestra en el contador de calidad.
- El lector rechaza valores de perfil desconocidos antes de aplicarlos.
- Se puede recorrer los perfiles desde el menú de pausa o con `P`.

Validación pendiente:
- Prueba visual de los perfiles con WebGL habilitado.
