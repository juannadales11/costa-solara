# Guia de contribucion

Costa Solara es un proyecto original. Las contribuciones deben mantener una escala coherente, funcionar en navegadores web y no incorporar marcas reales ni contenido extraido de otros juegos.

## Preparar el entorno

- Python 3 y Firefox o Chromium/Chrome para ejecutar el juego.
- Node.js 18 o posterior para las comprobaciones locales y CI.
- No hace falta instalar paquetes npm para ejecutar el proyecto.

```sh
./ViceCity firefox
python3 scripts/check_project.py
```

La comprobacion automatica valida la sintaxis del lanzador y del modulo JavaScript, los archivos principales y el limite de tamano por archivo de GitHub. La prueba visual requiere WebGL habilitado y debe indicarse si no se pudo realizar.

## Flujo de trabajo

1. Abre o busca un issue para describir el problema, el alcance y como comprobar que esta resuelto.
2. Crea una rama corta desde `main`, por ejemplo `feat/42-palm-trees`, `fix/57-car-exit` o `docs/asset-workflow`.
3. Haz cambios pequenos y relacionados. No incluyas archivos temporales, perfiles del navegador, partidas ni credenciales.
4. Ejecuta `python3 scripts/check_project.py` y prueba el juego en Firefox o Chromium cuando el cambio afecte a la experiencia.
5. Abre un pull request hacia `main`, enlaza el issue y completa la lista de comprobacion. Espera a que CI pase y solicita revision antes de integrar.

## Trabajar con Copilot compartido

El repositorio incluye instrucciones compartidas en `.github/copilot-instructions.md`. Copilot las aplica al trabajar
dentro del repositorio, en VS Code o como coding agent si el administrador ha habilitado esa capacidad en GitHub.

Flujo recomendado:

1. Crea o asigna un Issue con alcance concreto y criterios de aceptación.
2. Asigna ese Issue a Copilot o menciona al coding agent desde el Issue o pull request habilitado.
3. Copilot debe trabajar en una rama separada, no sobre `main`, y mantener el Issue actualizado.
4. Todo colaborador revisa el diff y puede continuar desde la misma rama antes de abrir el PR.
5. CI y revisión humana siguen siendo obligatorias; Copilot no integra cambios ni hace merge automático.

No basta con escribir una instrucción: la organización debe habilitar Copilot coding agent para el repositorio
y conceder permisos de Issues/Pull Requests. El push desde agentes locales seguirá necesitando autenticación Git
HTTPS o SSH.

Mensajes de commit recomendados: `feat:`, `fix:`, `docs:`, `assets:`, `test:` o `refactor:`.

## Modelos, texturas y audio

- Aporta recursos originales o con una licencia que permita redistribuirlos y usarlos en un juego web.
- Antes de incorporarlos, comprueba la licencia en la fuente original y registra en `ASSET_SOURCES.txt` el nombre, autor o editor, enlace directo, licencia, precio, formato, dimensiones/tamano y poligonos cuando esa informacion este disponible.
- No inventes atribuciones ni datos tecnicos. Si un dato no se puede verificar, indicalo.
- Conserva los archivos finales que necesita el juego; no agregues descargas fuente, exportaciones intermedias o duplicados sin una razon documentada.
- Optimiza modelos y texturas para navegador. No introduzcas archivos individuales de mas de 100 MiB; Git LFS no esta configurado.
- Incluye una captura o una descripcion de la prueba visual en cambios de escena cuando sea posible.

## Datos y secretos

No agregues tokens, claves, contrasenas, perfiles de navegador ni partidas personales al repositorio. Los colaboradores deben recibir acceso mediante la gestion de miembros de GitHub; nunca compartas un token para dar acceso.

## Configuracion recomendada de GitHub

Para el equipo que administre el repositorio:

- Usa `main` como rama predeterminada y protege esa rama.
- Requiere pull request, CI verde y al menos una revision antes de integrar.
- Desactiva los force-push en `main`.
- Habilita Issues y usa etiquetas como `bug`, `enhancement`, `assets`, `performance` y `documentation`.
- Da a cada companero el menor nivel de acceso que necesite y conserva la visibilidad privada acordada. La licencia MIT del codigo no reemplaza las licencias independientes de los recursos.
