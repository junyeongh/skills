"""Create the files of a workspace and its projects. Existing files are never replaced.

  python setup.py [--workspace DIR]                         CLAUDE.md and _projects
  python setup.py --project NAME ALIAS=PATH ... [--vscode]  also _projects/NAME; PATH is relative to DIR

DIR is the current folder unless given.
"""
import argparse, json, re, shutil
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "templates"
NAME = re.compile(r"[a-z0-9][a-z0-9._-]*")

README = """# {title}

| Repository | What it is | Open work |
| --- | --- | --- |
{rows}

- [Decisions](decisions.md): open questions first, then what was settled
- [Sessions](sessions/sessions.md): notes of each working session
- [Rationale](rationale/README.md): why things were chosen, and what was learned while building {title}

## Todo

The details of each branch are in the todo of its repository.

| Stage | Goal |
| --- | --- |

### Implementations

{projects}

### Tasks

## Backlog

Work that belongs to no single repository.
"""
SESSIONS = """# Sessions

Newest first.

| Session | Started | About |
| --- | --- | --- |
"""
RATIONALE = """# {title} rationale

Notes that are only about {title}.

- **understood**: the owner restated it correctly, applied it or built on it.
- **decided**: the owner chose or approved it.
- **unclear**: it was explained, but nothing shows that the owner took it in.

## Files

| File | Entries | Understood | Decided | Unclear |
| --- | --- | --- | --- | --- |

## Unclear entries
"""


def write(path, text):
    if path.exists():
        print(f"kept     {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"created  {path}")


def as_json(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def row(alias, path):
    folder = path.rsplit("/", 1)[-1]
    return (f"| [{folder}](../../{path}) |  | "
            f"[backlog](projects/{alias}/backlog.md), [todo](projects/{alias}/todo.md) |")


def set_up_workspace(root):
    template, target = TEMPLATES / "workspace-CLAUDE.md", root / "CLAUDE.md"
    if not target.exists():
        shutil.copyfile(template, target)
        print(f"created  {target}")
    elif target.read_bytes() == template.read_bytes():
        print(f"kept     {target}")
    else:
        print(f"differs  {target} is not the same as {template}; left as it is")
    (root / "_projects").mkdir(exist_ok=True)


def set_up_project(root, name, repos, vscode):
    folder, title = root / "_projects" / name, name[0].upper() + name[1:]
    config = folder / "project.json"
    known = json.loads(config.read_text(encoding="utf-8")) if config.exists() else None
    if known is None:
        write(config, as_json({"project": name, "repos": {a: {"path": p} for a, p in repos.items()}}))
    else:
        for alias, path in repos.items():
            if alias in known["repos"] and known["repos"][alias]["path"] != path:
                raise SystemExit(f"{alias} is already {known['repos'][alias]['path']} in {config}")
        added = {a: p for a, p in repos.items() if a not in known["repos"]}
        if added:
            known["repos"].update({a: {"path": p} for a, p in added.items()})
            config.write_text(as_json(known), encoding="utf-8", newline="\n")
            print(f"updated  {config}")
            print("to edit  add to the table in README.md:")
            for alias, path in added.items():
                print("         " + row(alias, path))
            print("to edit  add under Implementations in README.md: " + ", ".join(f"#### {a}" for a in added))
            if list(folder.glob("*.code-workspace")):
                print("to edit  add the repository to the .code-workspace file")
    write(folder / "README.md", README.format(title=title, rows="\n".join(row(a, p) for a, p in repos.items()),
                                               projects="\n\n".join(f"#### {a}" for a in repos)))
    write(folder / "decisions.md", "# Decisions\n\n## Open\n\n## Settled\n")
    write(folder / "sessions" / "sessions.md", SESSIONS)
    write(folder / "rationale" / "README.md", RATIONALE.format(title=title))
    for alias in repos:
        write(folder / "projects" / alias / "backlog.md", "# Backlog\n")
        write(folder / "projects" / alias / "todo.md", "# Todo\n")
    if vscode:
        folders = [{"path": f"../../{p}", "name": a} for a, p in repos.items()] + [{"path": ".", "name": "_project"}]
        write(folder / f"{name}.code-workspace", as_json({"folders": folders, "settings": {}}))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--workspace", type=Path, default=Path.cwd())
    ap.add_argument("--project")
    ap.add_argument("--vscode", action="store_true")
    ap.add_argument("repos", nargs="*", metavar="ALIAS=PATH")
    a = ap.parse_args()
    root = a.workspace.resolve()
    if not root.is_dir():
        raise SystemExit(f"{root} is not a folder")
    if (root / ".git").exists():
        raise SystemExit(f"{root} is a repository; use the folder that holds the repositories")
    if bool(a.project) != bool(a.repos):
        raise SystemExit("give both --project and at least one ALIAS=PATH")
    repos = {}
    for item in a.repos:
        alias, _, path = item.partition("=")
        path = path.replace("\\", "/").strip("/")
        if not NAME.fullmatch(alias) or not path or alias in repos:
            raise SystemExit(f"{item}: expected a new lower-case ALIAS=PATH")
        if not (root / path / ".git").exists():
            raise SystemExit(f"{root / path} is not a git repository")
        repos[alias] = path
    if a.project and not NAME.fullmatch(a.project):
        raise SystemExit(f"{a.project}: use a short lower-case name")
    set_up_workspace(root)
    if a.project:
        set_up_project(root, a.project, repos, a.vscode)


if __name__ == "__main__":
    main()
