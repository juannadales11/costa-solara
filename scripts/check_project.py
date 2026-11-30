#!/usr/bin/env python3
"""Run dependency-free syntax and asset checks for Costa Solara."""

import re
import shutil
import struct
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MAX_GITHUB_FILE_BYTES = 100 * 1024 * 1024
IGNORED_DIRECTORIES = {".git", "__pycache__", "node_modules", ".venv", "venv"}
REQUIRED_FILES = (
    "index.html",
    "ViceCity",
    "assets/models/modular_street_seating.glb",
    "assets/hdri/kloofendal_2k.hdr",
    "assets/pbr/asphalt-2k/color.jpg",
    "assets/pbr/asphalt-2k/normalgl.jpg",
    "assets/pbr/asphalt-2k/roughness.jpg",
    "assets/pbr/concrete-2k/color.jpg",
    "assets/pbr/concrete-2k/normalgl.jpg",
    "assets/pbr/concrete-2k/roughness.jpg",
    "vendor/three/build/three.module.js",
    "vendor/three/LICENSE",
    "src/core/EventBus.js",
    "src/core/GameState.js",
    "src/systems/SaveSystem.js",
)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def check_file_inventory():
    for relative_path in REQUIRED_FILES:
        path = ROOT / relative_path
        require(path.is_file(), f"Required project file is missing: {relative_path}")
        require(path.stat().st_size > 0, f"Required project file is empty: {relative_path}")

    oversized = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or any(part in IGNORED_DIRECTORIES for part in path.parts):
            continue
        if path.stat().st_size > MAX_GITHUB_FILE_BYTES:
            oversized.append(path.relative_to(ROOT).as_posix())
    require(
        not oversized,
        "Files exceed GitHub's 100 MiB per-file limit: " + ", ".join(oversized),
    )
    print("OK: required files exist and no project file exceeds 100 MiB")


def check_python_syntax():
    launcher = ROOT / "ViceCity"
    compile(launcher.read_text(encoding="utf-8"), str(launcher), "exec")
    print("OK: launcher Python syntax")


def check_javascript_syntax():
    node = shutil.which("node")
    require(node is not None, "Node.js 18 or later is required to check JavaScript syntax")

    html = (ROOT / "index.html").read_text(encoding="utf-8")
    modules = re.findall(
        r"<script\b(?=[^>]*\btype\s*=\s*['\"]module['\"])[^>]*>(.*?)</script\s*>",
        html,
        flags=re.IGNORECASE | re.DOTALL,
    )
    require(modules, "No inline JavaScript module was found in index.html")

    with tempfile.TemporaryDirectory(prefix="costa-solara-check-") as directory:
        for index, source in enumerate(modules):
            module_path = Path(directory) / f"module-{index}.mjs"
            module_path.write_text(source, encoding="utf-8")
            subprocess.run([node, "--check", str(module_path)], cwd=ROOT, check=True)
        module_count = len(modules)
        for index, source_path in enumerate(sorted((ROOT / "src").rglob("*.js"))):
            module_path = Path(directory) / f"src-module-{index}.mjs"
            module_path.write_text(source_path.read_text(encoding="utf-8"), encoding="utf-8")
            subprocess.run([node, "--check", str(module_path)], cwd=ROOT, check=True)
            module_count += 1
    print(f"OK: syntax of {len(modules)} inline and {module_count - len(modules)} src JavaScript module(s)")


def check_asset_headers():
    model_path = ROOT / "assets/models/modular_street_seating.glb"
    header = model_path.read_bytes()[:12]
    require(len(header) == 12, "GLB file is truncated")
    magic, version, declared_length = struct.unpack("<4sII", header)
    require(magic == b"glTF", "GLB file has an invalid magic header")
    require(version == 2, f"Unsupported GLB version: {version}")
    require(declared_length == model_path.stat().st_size, "GLB declared length does not match file size")

    hdri_path = ROOT / "assets/hdri/kloofendal_2k.hdr"
    require(
        hdri_path.read_bytes().startswith((b"#?RADIANCE", b"#?RGBE")),
        "HDRI file has an invalid Radiance header",
    )

    texture_paths = (
        ROOT / "assets/pbr/asphalt-2k/color.jpg",
        ROOT / "assets/pbr/asphalt-2k/normalgl.jpg",
        ROOT / "assets/pbr/asphalt-2k/roughness.jpg",
        ROOT / "assets/pbr/concrete-2k/color.jpg",
        ROOT / "assets/pbr/concrete-2k/normalgl.jpg",
        ROOT / "assets/pbr/concrete-2k/roughness.jpg",
    )
    for path in texture_paths:
        require(path.read_bytes().startswith(b"\xff\xd8\xff"), f"Invalid JPEG header: {path.relative_to(ROOT)}")
    print("OK: GLB, HDRI, and PBR texture headers")


def check_phase_one_contracts():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    src_text = "\n".join(
        path.read_text(encoding="utf-8")
        for path in sorted((ROOT / "src").rglob("*.js"))
    )
    stability_text = html + "\n" + src_text
    required_contracts = (
        ("SAVE_VERSION", "No existe versionado de partidas"),
        ("GameState.normalizarPartida", "No existe normalización de partidas"),
        ("if (!this.estaJugando)", "El bucle no se detiene al pausar"),
        ("Math.abs(vehiculo.velocidad) > 2.5", "No se bloquea la salida de vehículos en movimiento"),
        ("No hay una partida activa para guardar", "No se protege el guardado sin partida activa"),
        ("PERFILES_GRAFICOS", "No existen perfiles gráficos"),
        ("costa-solara.graphics-profile", "No se define la clave de preferencia gráfica"),
        ("establecerPerfilGrafico", "No se puede seleccionar un perfil gráfico"),
        ("localStorage.setItem(CLAVE_PREFERENCIA_GRAFICA", "No se persiste el perfil gráfico"),
        ("'auto', 'bajo', 'medio', 'alto', 'ultra'", "Falta el perfil adaptativo en el selector"),
        ("id=\"btn-calidad\"", "No hay selector gráfico en el menú de pausa"),
        ("ciclarPerfilGrafico", "No se puede recorrer el selector de perfiles"),
    )
    missing = [message for contract, message in required_contracts if contract not in stability_text]
    require(not missing, "Phase 1 contract failure: " + "; ".join(missing))
    print("OK: phase 1 stability contracts")


def main():
    check_file_inventory()
    check_python_syntax()
    check_javascript_syntax()
    check_asset_headers()
    check_phase_one_contracts()


if __name__ == "__main__":
    main()
