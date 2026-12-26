#!/usr/bin/env python3
"""
1-Click Dependency Installer for H3 MultiTrack Studio • H3 Director (EN / FR / 中文 / ES)
=========================================================================================
Prompts the user to select their `ComfyUI/custom_nodes` directory, then automatically:
  1. Installs the bundled `ComfyUI-H3-MultiTrack-ContinuumEZ` custom node (with H3 Director continuity & Sol-Attn H3).
  2. Clones or downloads (GitHub ZIP fallback if Git is not installed):
       • ComfyUI-KJNodes              (https://github.com/kijai/ComfyUI-KJNodes)
       • ComfyUI-H3-CrispVAE          (https://github.com/dheeai/ComfyUI-H3-CrispVAE)
  3. Detects ComfyUI's own Python environment (.venv / python_embeded / venv) and installs
     all Python pip dependencies safely (never overwriting PyTorch/CUDA).
  4. Prepares `ComfyUI/models/*` subfolders and installs the workflow JSON into
     `ComfyUI/user/default/workflows/`.
"""

from __future__ import annotations

import argparse
import io
import locale
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

# Ensure UTF-8 console output on Windows
if os.name == "nt":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

WORKFLOW_FILENAME = "MultiTrack_ContinuumEZ_3LoRA_Community.json"
GUIDE_FILENAME = "Guide_MultiTrack_ContinuumEZ_4Langs.html"
BUNDLED_NODE_NAME = "ComfyUI-H3-MultiTrack-ContinuumEZ"

EXTERNAL_REPOS = [
    {
        "name": "ComfyUI-KJNodes",
        "owner": "kijai",
        "repo": "ComfyUI-KJNodes",
        "branch": "main",
        "optional": False,
        "required_marker": ("nodes/ltxv_nodes.py", "_per_thread_int8_i64"),
    },
    {
        "name": "ComfyUI-H3-CrispVAE",
        "owner": "dheeai",
        "repo": "ComfyUI-H3-CrispVAE",
        "branch": "main",
        "optional": False,
    },
]

PROTECTED_TORCH_PKGS = {
    "torch",
    "torchvision",
    "torchaudio",
    "xformers",
    "triton",
    "triton-windows",
}

MODEL_SUBDIRS = [
    "diffusion_models",
    "text_encoders",
    "vae",
    "vae_approx",
    "latent_upscale_models",
    "loras",
]

MESSAGES = {
    "fr": {
        "banner": "H3 MULTITRACK STUDIO • H3 DIRECTOR — INSTALLATEUR AUTOMATIQUE",
        "pick_prompt": "Veuillez cibler votre dossier ComfyUI/custom_nodes...",
        "console_prompt": "Entrez ou collez le chemin de votre dossier ComfyUI/custom_nodes (ou Entrée pour annuler) : ",
        "cancelled": "Installation annulée (aucun dossier sélectionné).",
        "target_ok": "Dossier custom_nodes ciblé : {path}",
        "python_ok": "Environnement Python ComfyUI détecté : {py}",
        "step1": "[1/5] Installation du nœud principal ComfyUI-H3-MultiTrack-ContinuumEZ...",
        "step2": "[2/5] Installation / mise à jour des custom nodes GitHub requis...",
        "step3": "[3/5] Installation des dépendances Python (pip) dans l'environnement ComfyUI...",
        "step4": "[4/5] Préparation des dossiers modèles & copie du workflow dans ComfyUI...",
        "step5": "[5/5] Vérification finale de l'installation...",
        "already_present": "  ✓ Déjà installé : {name}",
        "updated_git": "  ✓ Mis à jour via Git : {name}",
        "cloned_git": "  ✓ Cloné via Git : {name}",
        "downloaded_zip": "  ✓ Téléchargé & extrait depuis GitHub ZIP : {name}",
        "optional_skip": "  ℹ Optionnel ignoré ({name}) : {err}",
        "pip_ok": "  ✓ Dépendances Python installées et vérifiées.",
        "wf_copied": "  ✓ Workflow copié dans : {path}",
        "done_title": "✅ INSTALLATION TERMINÉE AVEC SUCCÈS !",
        "done_hint": (
            "Prochaines étapes :\n"
            "  1. Redémarrez ComfyUI (et appuyez sur F5 dans le navigateur).\n"
            "  2. Ouvrez '{wf}' depuis l'onglet Workflows de ComfyUI.\n"
            "  3. Consultez la note du workflow ou '{guide}' pour les liens des modèles MiniMax H3."
        ),
    },
    "en": {
        "banner": "H3 MULTITRACK STUDIO • H3 DIRECTOR — AUTOMATIC INSTALLER",
        "pick_prompt": "Please select your ComfyUI/custom_nodes folder...",
        "console_prompt": "Paste the path to your ComfyUI/custom_nodes folder (or press Enter to cancel): ",
        "cancelled": "Installation cancelled (no folder selected).",
        "target_ok": "Target custom_nodes folder: {path}",
        "python_ok": "Detected ComfyUI Python environment: {py}",
        "step1": "[1/5] Installing bundled ComfyUI-H3-MultiTrack-ContinuumEZ...",
        "step2": "[2/5] Installing / updating required GitHub custom nodes...",
        "step3": "[3/5] Installing Python (pip) dependencies into ComfyUI's environment...",
        "step4": "[4/5] Preparing model folders & installing workflow into ComfyUI...",
        "step5": "[5/5] Running final verification...",
        "already_present": "  ✓ Already installed: {name}",
        "updated_git": "  ✓ Updated via Git: {name}",
        "cloned_git": "  ✓ Cloned via Git: {name}",
        "downloaded_zip": "  ✓ Downloaded & extracted from GitHub ZIP: {name}",
        "optional_skip": "  ℹ Optional pack skipped ({name}): {err}",
        "pip_ok": "  ✓ Python dependencies installed and verified.",
        "wf_copied": "  ✓ Workflow copied to: {path}",
        "done_title": "✅ INSTALLATION COMPLETED SUCCESSFULLY!",
        "done_hint": (
            "Next steps:\n"
            "  1. Restart ComfyUI (and refresh your browser with F5).\n"
            "  2. Open '{wf}' from ComfyUI's Workflows sidebar.\n"
            "  3. Check the workflow Note or '{guide}' for MiniMax H3 base model links."
        ),
    },
    "zh": {
        "banner": "H3 多轨导演工作台 • H3 DIRECTOR — 一键依赖安装程序",
        "pick_prompt": "请选择您的 ComfyUI/custom_nodes 文件夹...",
        "console_prompt": "请输入或粘贴 ComfyUI/custom_nodes 文件夹路径（直接回车取消）：",
        "cancelled": "已取消安装（未选择任何文件夹）。",
        "target_ok": "目标 custom_nodes 目录：{path}",
        "python_ok": "已检测到 ComfyUI Python 环境：{py}",
        "step1": "[1/5] 正在安装核心节点包 ComfyUI-H3-MultiTrack-ContinuumEZ...",
        "step2": "[2/5] 正在安装 / 更新必需的 GitHub 自定义节点...",
        "step3": "[3/5] 正在向 ComfyUI 环境安装 Python (pip) 依赖包...",
        "step4": "[4/5] 正在创建模型子目录并导入工作流文件...",
        "step5": "[5/5] 正在进行最终完整性校验...",
        "already_present": "  ✓ 已存在并就绪：{name}",
        "updated_git": "  ✓ 已通过 Git 更新：{name}",
        "cloned_git": "  ✓ 已通过 Git 克隆：{name}",
        "downloaded_zip": "  ✓ 已从 GitHub ZIP 下载并解压：{name}",
        "optional_skip": "  ℹ 可选加速包已跳过 ({name})：{err}",
        "pip_ok": "  ✓ Python 依赖包已全部安装就绪。",
        "wf_copied": "  ✓ 工作流已复制到：{path}",
        "done_title": "✅ 所有依赖安装成功！",
        "done_hint": (
            "后续步骤：\n"
            "  1. 重启 ComfyUI（并在浏览器按 F5 刷新页面）。\n"
            "  2. 在 ComfyUI 左侧工作流列表中打开 '{wf}'。\n"
            "  3. 模型下载链接请查看画布说明便签或打开 '{guide}'。"
        ),
    },
    "es": {
        "banner": "H3 MULTITRACK STUDIO • H3 DIRECTOR — INSTALADOR AUTOMÁTICO",
        "pick_prompt": "Por favor, selecciona tu carpeta ComfyUI/custom_nodes...",
        "console_prompt": "Pega la ruta de tu carpeta ComfyUI/custom_nodes (o pulsa Intro para cancelar): ",
        "cancelled": "Instalación cancelada (ninguna carpeta seleccionada).",
        "target_ok": "Carpeta custom_nodes seleccionada: {path}",
        "python_ok": "Entorno Python de ComfyUI detectado: {py}",
        "step1": "[1/5] Instalando el nodo principal ComfyUI-H3-MultiTrack-ContinuumEZ...",
        "step2": "[2/5] Instalando / actualizando los custom nodes requeridos desde GitHub...",
        "step3": "[3/5] Instalando dependencias Python (pip) en el entorno de ComfyUI...",
        "step4": "[4/5] Preparando carpetas de modelos y copiando el workflow en ComfyUI...",
        "step5": "[5/5] Verificando la instalación...",
        "already_present": "  ✓ Ya instalado: {name}",
        "updated_git": "  ✓ Actualizado vía Git: {name}",
        "cloned_git": "  ✓ Clonado vía Git: {name}",
        "downloaded_zip": "  ✓ Descargado y extraído desde GitHub ZIP: {name}",
        "optional_skip": "  ℹ Paquete opcional omitido ({name}): {err}",
        "pip_ok": "  ✓ Dependencias Python instaladas y verificadas.",
        "wf_copied": "  ✓ Workflow copiado en: {path}",
        "done_title": "✅ ¡INSTALACIÓN COMPLETADA CON ÉXITO!",
        "done_hint": (
            "Siguientes pasos:\n"
            "  1. Reinicia ComfyUI (y pulsa F5 en tu navegador).\n"
            "  2. Abre '{wf}' desde el panel Workflows de ComfyUI.\n"
            "  3. Consulta la Nota del workflow o '{guide}' para descargar los modelos base."
        ),
    },
}


def detect_lang(explicit: str | None = None) -> str:
    if explicit and explicit.lower()[:2] in MESSAGES:
        return explicit.lower()[:2]
    env_lang = (
        os.environ.get("H3EZ_LANG")
        or os.environ.get("LC_ALL")
        or os.environ.get("LC_MESSAGES")
        or os.environ.get("LANG")
        or ""
    )
    if not env_lang and os.name == "nt":
        try:
            import ctypes

            lcid = ctypes.windll.kernel32.GetUserDefaultUILanguage()
            primary = lcid & 0x3FF
            if primary == 0x0C:
                return "fr"
            if primary == 0x04:
                return "zh"
            if primary == 0x0A:
                return "es"
            return "en"
        except Exception:
            pass
    if not env_lang:
        try:
            env_lang = locale.getlocale()[0] or ""
        except Exception:
            env_lang = ""
    low = env_lang.lower()
    if low.startswith(("fr", "french")):
        return "fr"
    if low.startswith(("zh", "chinese")):
        return "zh"
    if low.startswith(("es", "spanish")):
        return "es"
    return "en"


def pick_folder_interactive(msg: dict[str, str]) -> Path | None:
    print(msg["pick_prompt"])
    # 1. Try tkinter GUI folder dialog
    try:
        import tkinter as tk
        from tkinter import filedialog

        root = tk.Tk()
        root.withdraw()
        try:
            root.attributes("-topmost", True)
        except Exception:
            pass
        chosen = filedialog.askdirectory(title=msg["pick_prompt"], mustexist=False)
        root.destroy()
        if chosen:
            return Path(chosen)
    except Exception:
        pass

    # 2. Fallback to console input
    try:
        raw = input(msg["console_prompt"]).strip().strip('"').strip("'")
        if raw:
            return Path(raw)
    except (EOFError, KeyboardInterrupt):
        return None
    return None


def normalize_custom_nodes_dir(chosen: Path) -> Path:
    chosen = chosen.expanduser().resolve()
    if chosen.name.lower() == "custom_nodes":
        chosen.mkdir(parents=True, exist_ok=True)
        return chosen
    # User picked a child folder inside custom_nodes (e.g. custom_nodes/SomePack)
    if chosen.parent.name.lower() == "custom_nodes":
        return chosen.parent
    # User picked the ComfyUI root folder containing custom_nodes/
    if (chosen / "custom_nodes").is_dir() or (chosen / "main.py").is_file() or (chosen / "nodes.py").is_file():
        target = chosen / "custom_nodes"
        target.mkdir(parents=True, exist_ok=True)
        return target
    # User picked ComfyUI Desktop wrapper folder containing ComfyUI/custom_nodes
    if (chosen / "ComfyUI" / "custom_nodes").is_dir() or (chosen / "ComfyUI" / "main.py").is_file():
        target = chosen / "ComfyUI" / "custom_nodes"
        target.mkdir(parents=True, exist_ok=True)
        return target
    # Otherwise, use the chosen directory directly if named custom* or create custom_nodes inside if it has models/
    if (chosen / "models").is_dir():
        target = chosen / "custom_nodes"
        target.mkdir(parents=True, exist_ok=True)
        return target
    chosen.mkdir(parents=True, exist_ok=True)
    return chosen


def find_comfy_root(custom_nodes_dir: Path) -> Path | None:
    parent = custom_nodes_dir.parent
    if (parent / "models").is_dir() or (parent / "main.py").is_file() or (parent / "user").is_dir():
        return parent
    if (parent / "ComfyUI" / "models").is_dir():
        return parent / "ComfyUI"
    return parent


def find_comfy_python(custom_nodes_dir: Path) -> str:
    """Locate the Python interpreter belonging to the targeted ComfyUI installation."""
    explicit_py = os.environ.get("H3EZ_COMFY_PYTHON", "").strip()
    if explicit_py and Path(explicit_py).is_file():
        return str(Path(explicit_py).resolve())

    base = custom_nodes_dir.parent
    ancestors = [base]
    if base.parent != base:
        ancestors.append(base.parent)
        if base.parent.parent != base.parent:
            ancestors.append(base.parent.parent)

    rel_candidates = (
        [
            ".venv/Scripts/python.exe",
            "venv/Scripts/python.exe",
            "python_embeded/python.exe",
            "python_embedded/python.exe",
            "standalone-env/python.exe",
            "env/Scripts/python.exe",
            "ComfyUI/.venv/Scripts/python.exe",
            "ComfyUI/venv/Scripts/python.exe",
        ]
        if os.name == "nt"
        else [
            ".venv/bin/python",
            ".venv/bin/python3",
            "venv/bin/python",
            "venv/bin/python3",
            "env/bin/python",
            "ComfyUI/.venv/bin/python",
        ]
    )

    for anc in ancestors:
        for rel in rel_candidates:
            cand = anc / rel
            if cand.is_file():
                return str(cand.resolve())

    return sys.executable


def find_bundled_asset(script_dir: Path, name: str, custom_nodes_fallback: Path | None = None) -> Path | None:
    search_locations = [
        script_dir / name,
        script_dir / "H3_MultiTrack_ContinuumEZ_Community_Pack" / name,
        script_dir.parent / name,
    ]
    if custom_nodes_fallback is not None:
        search_locations.append(custom_nodes_fallback / name)
    for loc in search_locations:
        if loc.exists():
            return loc.resolve()
    return None


def copy_bundled_custom_node(src_dir: Path, dst_dir: Path) -> None:
    if src_dir.resolve() == dst_dir.resolve():
        return
    ignore_fn = shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo", ".git", ".DS_Store")
    if dst_dir.exists():
        shutil.rmtree(dst_dir)
    shutil.copytree(src_dir, dst_dir, ignore=ignore_fn)


def find_git_executable(custom_nodes_dir: Path) -> str | None:
    git_cmd = shutil.which("git")
    if git_cmd:
        return git_cmd
    if os.name == "nt":
        base = custom_nodes_dir.parent
        for anc in (base, base.parent, base.parent.parent):
            for rel in (
                "git/cmd/git.exe",
                "git/bin/git.exe",
                "PortableGit/cmd/git.exe",
                "PortableGit/bin/git.exe",
            ):
                cand = anc / rel
                if cand.is_file():
                    return str(cand)
    return None


def download_and_extract_github_zip(owner: str, repo: str, branch: str, dest_dir: Path) -> None:
    branches_to_try = [branch] + (["master"] if branch != "master" else ["main"])
    last_err: Exception | None = None
    for br in branches_to_try:
        url = f"https://github.com/{owner}/{repo}/archive/refs/heads/{br}.zip"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ComfyUI-H3-Installer/1.0"})
            with urllib.request.urlopen(req, timeout=90) as resp:
                data = resp.read()
            with tempfile.TemporaryDirectory() as tmp:
                tmp_path = Path(tmp)
                with zipfile.ZipFile(io.BytesIO(data)) as zf:
                    zf.extractall(tmp_path)
                extracted_dirs = [p for p in tmp_path.iterdir() if p.is_dir()]
                src_extracted = extracted_dirs[0] if len(extracted_dirs) == 1 else tmp_path
                if dest_dir.exists():
                    shutil.rmtree(dest_dir)
                shutil.copytree(src_extracted, dest_dir)
            return
        except Exception as exc:
            last_err = exc
    raise RuntimeError(f"Failed to download {owner}/{repo} from GitHub: {last_err}")


def install_or_update_repo(
    spec: dict[str, object],
    custom_nodes_dir: Path,
    git_exe: str | None,
    msg: dict[str, str],
    skip_update: bool = False,
) -> None:
    name = str(spec["name"])
    owner = str(spec["owner"])
    repo = str(spec["repo"])
    branch = str(spec.get("branch", "main"))
    optional = bool(spec.get("optional", False))
    repo_url = f"https://github.com/{owner}/{repo}.git"
    dest = custom_nodes_dir / name

    try:
        needs_upgrade = False
        marker = spec.get("required_marker")
        if dest.is_dir() and isinstance(marker, tuple) and len(marker) == 2:
            rel_file, token = str(marker[0]), str(marker[1])
            check_file = dest / rel_file
            if not check_file.is_file():
                needs_upgrade = True
            else:
                txt = check_file.read_text(encoding="utf-8", errors="ignore")
                if token not in txt:
                    needs_upgrade = True

        if dest.is_dir() and any(dest.iterdir()) and not needs_upgrade:
            if not skip_update and git_exe and (dest / ".git").exists():
                proc = subprocess.run(
                    [git_exe, "-C", str(dest), "pull", "--ff-only"],
                    capture_output=True,
                    text=True,
                    timeout=90,
                )
                if proc.returncode == 0:
                    print(msg["updated_git"].format(name=name))
                    return
            print(msg["already_present"].format(name=name))
            return

        if dest.is_dir() and needs_upgrade:
            if not skip_update and git_exe and (dest / ".git").exists():
                proc = subprocess.run(
                    [git_exe, "-C", str(dest), "pull", "--ff-only"],
                    capture_output=True,
                    text=True,
                    timeout=90,
                )
                if proc.returncode == 0:
                    print(msg["updated_git"].format(name=name))
                    return
            # Existing non-git or outdated ComfyUI-Manager install: replace cleanly
            shutil.rmtree(dest, ignore_errors=True)

        if git_exe:
            proc = subprocess.run(
                [git_exe, "clone", "--depth", "1", repo_url, str(dest)],
                capture_output=True,
                text=True,
                timeout=180,
            )
            if proc.returncode == 0 and dest.is_dir():
                print(msg["cloned_git"].format(name=name))
                return

        download_and_extract_github_zip(owner, repo, branch, dest)
        print(msg["downloaded_zip"].format(name=name))
    except Exception as exc:
        if optional:
            print(msg["optional_skip"].format(name=name, err=exc))
        else:
            raise


def python_has_module(python_exe: str, mod_name: str) -> bool:
    proc = subprocess.run(
        [python_exe, "-c", f"import {mod_name}"],
        capture_output=True,
        text=True,
    )
    return proc.returncode == 0


def collect_safe_requirements(custom_nodes_dir: Path, python_exe: str) -> list[str]:
    has_cv2 = python_has_module(python_exe, "cv2")
    node_names = [
        BUNDLED_NODE_NAME,
        "ComfyUI-KJNodes",
        "ComfyUI-H3-CrispVAE",
    ]
    collected: list[str] = []
    seen_keys: set[str] = set()

    for nname in node_names:
        req_file = custom_nodes_dir / nname / "requirements.txt"
        if not req_file.is_file():
            continue
        for raw_line in req_file.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw_line.split("#", 1)[0].strip()
            if not line or line.startswith("-"):
                continue
            pkg_base = re.split(r"[<>=!~\[\s;]", line, maxsplit=1)[0].strip().lower().replace("_", "-")
            if not pkg_base or pkg_base in PROTECTED_TORCH_PKGS:
                continue
            if pkg_base in ("opencv-python-headless", "opencv-python", "opencv-contrib-python") and has_cv2:
                continue
            if pkg_base not in seen_keys:
                seen_keys.add(pkg_base)
                collected.append(line)
    return collected


def install_pip_requirements(python_exe: str, requirements: list[str]) -> None:
    if not requirements:
        return
    # Check if standard pip is available in target Python
    pip_check = subprocess.run(
        [python_exe, "-m", "pip", "--version"],
        capture_output=True,
        text=True,
    )
    if pip_check.returncode == 0:
        cmd = [
            python_exe,
            "-m",
            "pip",
            "install",
            "--no-warn-script-location",
            "--disable-pip-version-check",
            *requirements,
        ]
        subprocess.run(cmd, check=True)
        return

    # Fallback 1: uv module inside ComfyUI Desktop Python
    uv_check = subprocess.run(
        [python_exe, "-m", "uv", "--version"],
        capture_output=True,
        text=True,
    )
    if uv_check.returncode == 0:
        subprocess.run(
            [python_exe, "-m", "uv", "pip", "install", "--python", python_exe, *requirements],
            check=True,
        )
        return

    # Fallback 2: bootstrap pip via ensurepip
    subprocess.run([python_exe, "-m", "ensurepip", "--upgrade"], check=False)
    subprocess.run(
        [python_exe, "-m", "pip", "install", "--no-warn-script-location", *requirements],
        check=True,
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install all custom node and Python dependencies for H3 MultiTrack Continuum-EZ."
    )
    parser.add_argument("--target", type=str, default="", help="Path to ComfyUI/custom_nodes")
    parser.add_argument("--lang", type=str, default="", help="Language code: en, fr, zh, es")
    parser.add_argument("--skip-git-pull", action="store_true", help="Skip git pull on already-installed repos")
    parser.add_argument("--skip-pip", action="store_true", help="Skip pip install step (dry-run testing)")
    args = parser.parse_args()

    lang = detect_lang(args.lang)
    msg = MESSAGES[lang]
    script_dir = Path(__file__).resolve().parent

    print("=" * 72)
    print(f"  {msg['banner']}")
    print("=" * 72)

    if args.target:
        raw_target = Path(args.target)
    else:
        picked = pick_folder_interactive(msg)
        if not picked:
            print(msg["cancelled"])
            return 0
        raw_target = picked

    custom_nodes_dir = normalize_custom_nodes_dir(raw_target)
    comfy_root = find_comfy_root(custom_nodes_dir)
    comfy_python = find_comfy_python(custom_nodes_dir)

    print(msg["target_ok"].format(path=custom_nodes_dir))
    print(msg["python_ok"].format(py=comfy_python))
    print("-" * 72)

    # 1. Bundled ComfyUI-H3-MultiTrack-ContinuumEZ
    print(msg["step1"])
    bundled_src = find_bundled_asset(script_dir, BUNDLED_NODE_NAME, custom_nodes_fallback=custom_nodes_dir)
    if bundled_src is None or not bundled_src.is_dir():
        raise FileNotFoundError(
            f"Could not find bundled folder '{BUNDLED_NODE_NAME}' next to {script_dir}."
        )
    dst_bundled = custom_nodes_dir / BUNDLED_NODE_NAME
    copy_bundled_custom_node(bundled_src, dst_bundled)
    print(f"  ✓ {BUNDLED_NODE_NAME} -> {dst_bundled}")

    # 2. External GitHub Custom Nodes
    print(msg["step2"])
    git_exe = find_git_executable(custom_nodes_dir)
    for repo_spec in EXTERNAL_REPOS:
        install_or_update_repo(
            repo_spec,
            custom_nodes_dir,
            git_exe,
            msg,
            skip_update=args.skip_git_pull,
        )

    # 3. Python pip requirements
    print(msg["step3"])
    reqs = collect_safe_requirements(custom_nodes_dir, comfy_python)
    if not args.skip_pip:
        install_pip_requirements(comfy_python, reqs)
    print(msg["pip_ok"])

    # 4. Model directories & Workflow JSON copy
    print(msg["step4"])
    if comfy_root is not None:
        models_root = comfy_root / "models"
        for sub in MODEL_SUBDIRS:
            (models_root / sub).mkdir(parents=True, exist_ok=True)
        wf_src = find_bundled_asset(script_dir, WORKFLOW_FILENAME)
        if wf_src is not None and wf_src.is_file():
            wf_dst_dir = comfy_root / "user" / "default" / "workflows"
            wf_dst_dir.mkdir(parents=True, exist_ok=True)
            wf_dst = wf_dst_dir / WORKFLOW_FILENAME
            if wf_src.resolve() != wf_dst.resolve():
                shutil.copy2(wf_src, wf_dst)
            print(msg["wf_copied"].format(path=wf_dst))

    # 5. Final Verification
    print(msg["step5"])
    required_dirs = [
        BUNDLED_NODE_NAME,
        "ComfyUI-KJNodes",
        "ComfyUI-H3-CrispVAE",
    ]
    missing = [d for d in required_dirs if not (custom_nodes_dir / d).is_dir()]
    if missing:
        raise RuntimeError(f"Missing required custom_nodes after install: {missing}")

    print("=" * 72)
    print(f"  {msg['done_title']}")
    print("=" * 72)
    print(msg["done_hint"].format(wf=WORKFLOW_FILENAME, guide=GUIDE_FILENAME))
    print()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"\n[ERROR] {exc}", file=sys.stderr)
        raise SystemExit(1)
