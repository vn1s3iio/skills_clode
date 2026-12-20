"""Install the bundled Codex skills for this user without touching sync tasks."""
from pathlib import Path
import argparse
import datetime
import sys
import tempfile

HERE = Path(__file__).resolve().parent


SKILLS = ("study-notes", "sync-folders")


def install(home, name):
    source = HERE / ".agents" / "skills" / name
    files = {"SKILL.md": (source / "SKILL.md").read_bytes()}
    if name == "sync-folders":
        files["README.md"] = (source / "README.md").read_bytes()
        files["sync_folders.py"] = (HERE / "sync_folders.py").read_bytes()
        compile(files["sync_folders.py"], "sync_folders.py", "exec")

    target = home / ".agents" / "skills" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_symlink() or (target.exists() and not target.is_dir()):
        raise SystemExit(f"Unexpected target: {target}")
    backup = None
    if target.exists():
        if all((target / k).is_file() and (target / k).read_bytes() == v for k, v in files.items()):
            print("Already installed:", target)
            return
        backups = home / ".agents" / f"{name}-backups"
        backups.mkdir(exist_ok=True)
        backup = backups / datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        stage = Path(temp) / "package"
        stage.mkdir()
        for filename, data in files.items():
            (stage / filename).write_bytes(data)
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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", nargs="?", choices=SKILLS, help="Default: install both skills")
    args = parser.parse_args()
    selected = (args.skill,) if args.skill else SKILLS
    for name in selected:
        install(Path.home(), name)
    print("Restart Codex and try", " or ".join("$" + name for name in selected))
