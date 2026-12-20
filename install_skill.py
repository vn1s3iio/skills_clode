"""Install the bundled Codex skills for this user without touching sync tasks."""
from pathlib import Path
import argparse
import datetime
import shutil
import sys
import tempfile

HERE = Path(__file__).resolve().parent


ROOT = HERE / ".agents" / "skills"


def discover():
    names = []
    for folder in sorted(ROOT.iterdir()):
        if folder.name.startswith(".") or folder.is_symlink() or not folder.is_dir():
            continue
        guide = folder / "SKILL.md"
        if guide.is_file() and not guide.is_symlink():
            names.append(folder.name)
    if not names:
        raise SystemExit(f"No skills found in {ROOT}")
    return names


def resources(source):
    for path in source.rglob("*"):
        relative = path.relative_to(source)
        if ".git" in relative.parts or "__pycache__" in relative.parts or path.suffix == ".pyc":
            continue
        if path.is_symlink():
            raise SystemExit(f"Unsupported symlink: {path}")
        if path.is_file():
            yield relative, path


def install(home, name):
    files = dict(resources(ROOT / name))
    # Keep supporting the original standalone CLI at the repository root.
    if name == "sync-folders":
        script = files.setdefault(Path("sync_folders.py"), HERE / "sync_folders.py")
        compile(script.read_bytes(), str(script), "exec")

    target = home / ".agents" / "skills" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_symlink() or (target.exists() and not target.is_dir()):
        raise SystemExit(f"Unexpected target: {target}")
    backup = None
    if target.exists():
        if all((target / k).is_file() and (target / k).read_bytes() == src.read_bytes()
               and (target / k).stat().st_mode == src.stat().st_mode
               for k, src in files.items()):
            print("Already installed:", target)
            return
        backups = home / ".agents" / f"{name}-backups"
        backups.mkdir(exist_ok=True)
        backup = backups / datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        stage = Path(temp) / "package"
        stage.mkdir()
        for filename, src in files.items():
            dest = stage / filename
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
        if backup:
            target.rename(backup)
            print("Previous version saved:", backup)
        try:
            stage.rename(target)
        except OSError:
            if backup:
                backup.rename(target)
            raise
    print("Installed:", target)


if __name__ == "__main__":
    if sys.version_info < (3, 10):
        raise SystemExit("Python 3.10+ required")
    skills = discover()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", nargs="?", choices=skills, help="Default: install all discovered skills")
    args = parser.parse_args()
    selected = (args.skill,) if args.skill else skills
    for name in selected:
        install(Path.home(), name)
    print("Restart Codex and try", " or ".join("$" + name for name in selected))
