# Costa Solara - Mundo Abierto

## Ejecutar sin conexión en Linux

1. Deja juntos el archivo `ViceCity`, `index.html`, `assets/` y `vendor/`.
2. Ejecuta `./ViceCity` para abrir Chromium o `./ViceCity firefox` para abrir Firefox.
3. Cierra la ventana del navegador para detener el servidor local.

El lanzador sirve el juego únicamente en `127.0.0.1`; Three.js y los recursos gráficos están incluidos en el proyecto. No se descargan dependencias ni se necesitan conexiones externas durante la ejecución. Se requiere Python 3 y Chromium/Chrome o Firefox. La partida 3D necesita que el navegador y el dispositivo admitan WebGL.

## Primera calle

La escena inicial usa pavimento y acera PBR a 2K, un HDRI diurno a 2K, mobiliario CC0 en GLB, tres peatones, tres coches de tráfico y un coche conducible con interior. El personaje se anima con un esqueleto procedural y tiene transiciones al entrar y salir del coche. El ambiente de viento y aves se sintetiza localmente.

El GLB del mobiliario se optimizó con glTF Transform 3.10.1 (tangentes MikkTSpace, geometría cuantizada y texturas WebP). Para repetir la conversión, usa el flujo completo de tangentes y validación de abajo.

### Preparar modelos en Blender

Importa el GLB/glTF, ajusta la escala a unidades métricas, aplica rotación y escala, centra el origen en la base y elimina geometría oculta. Mantén las ruedas como objetos separados, el interior del coche visible a través de cristales transparentes y la armature/acciones de un personaje. En Principled BSDF, conecta Base Color en sRGB y mapas Normal/Roughness como Non-Color; conserva texturas de 2K, reservando 4K para primeros planos. Exporta como glTF Binary (.glb) con modificadores aplicados y animaciones incluidas.

Para modelos con mapas normales, genera tangentes antes de optimizar:

```sh
npx @gltf-transform/cli@3.10.1 unweld entrada.gltf temporal.glb
npx @gltf-transform/cli@3.10.1 tangents temporal.glb temporal-tangentes.glb
npx @gltf-transform/cli@3.10.1 optimize temporal-tangentes.glb salida.glb --compress quantize --texture-compress webp --texture-size 2048
npx @gltf-transform/cli@3.10.1 validate salida.glb
```

## Guardados

Las partidas se guardan en IndexedDB y se conservan en el perfil local del navegador. El lanzador usa `~/.local/share/vice-city` para Chrome/Chromium y `~/.local/share/vice-city-firefox` para Firefox; en Snap, usa `~/snap/chromium/common/vice-city` o `~/snap/firefox/common/vice-city-firefox`.

## Licencias

Three.js 0.170.0 se incluye en `vendor/three/` bajo la licencia indicada en `vendor/three/LICENSE`. Las texturas y el HDRI incluidos están identificados en `ASSET_SOURCES.txt`.

El proyecto todavia no tiene una licencia global elegida. Las licencias de los recursos de terceros no sustituyen la licencia del codigo del juego. Consulta [ASSET_SOURCES.txt](ASSET_SOURCES.txt) antes de redistribuir o sustituir recursos.

## Colaborar en GitHub

El proyecto es una web estatica y autocontenida: no necesita `npm install` para ejecutarse. Python 3 sirve los archivos localmente; Node.js 18 o posterior solo es necesario para ejecutar la comprobacion automatica.

```sh
git clone <URL-del-repositorio>
cd <carpeta-del-proyecto>
./ViceCity firefox
python3 scripts/check_project.py
```

Consulta [CONTRIBUTING.md](CONTRIBUTING.md) para el flujo de ramas, revisiones y aportacion de recursos. Las solicitudes de cambio pasan por GitHub Actions y comprueban la sintaxis JavaScript/Python y la integridad de los recursos principales. No se requiere Git LFS para los archivos actuales.

La licencia global y la visibilidad del repositorio deben decidirse antes de publicarlo. No subas claves, archivos `.env`, partidas locales ni perfiles del navegador.
