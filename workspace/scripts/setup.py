"""Create the files of a workspace and its projects. Existing files are never replaced.

  python setup.py [--workspace DIR]                         CLAUDE.md and .projects
  python setup.py --project NAME ALIAS=PATH ... [--vscode]  also .projects/NAME, for several repositories,
                                                            and .project in each of them
  python setup.py --single PATH                             only PATH/.project, for one repository

DIR is the current folder unless given, and PATH is relative to it; --single . works inside a repository.
"""
import argparse, json, re, shutil, subprocess
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "templates"
PROJECTS, REPOSITORY = ".projects", ".project"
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
SINGLE_README = """# {title}

- [Backlog](backlog.md): what may come later
- [Decisions](decisions.md): open questions first, then what was settled
- [Sessions](sessions/sessions.md): notes of each working session
- [Rationale](rationale/README.md): why things were chosen, and what was learned while building {title}

## Todo

| Stage | Goal |
| --- | --- |

### Implementations

### Tasks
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


def row(path):
    folder = path.rsplit("/", 1)[-1]
    return (f"| [{folder}](../../{path}) |  | "
            f"[backlog](../../{path}/{REPOSITORY}/backlog.md), [todo](../../{path}/{REPOSITORY}/todo.md) |")


def set_up_workspace(root):
    template, target = TEMPLATES / "workspace-CLAUDE.md", root / "CLAUDE.md"
    if not target.exists():
        shutil.copyfile(template, target)
        print(f"created  {target}")
    elif target.read_bytes() == template.read_bytes():
        print(f"kept     {target}")
    else:
        print(f"differs  {target} is not the same as {template}; left as it is")
    (root / PROJECTS).mkdir(exist_ok=True)


def write_shared(folder, title):
    write(folder / "decisions.md", "# Decisions\n\n## Open\n\n## Settled\n")
    write(folder / "sessions" / "sessions.md", SESSIONS)
    write(folder / "rationale" / "README.md", RATIONALE.format(title=title))


def report_tracked(repo):
    ignored = subprocess.run(["git", "-C", str(repo), "check-ignore", "-q", f"{REPOSITORY}/backlog.md"])
    if ignored.returncode:
        print(f"to decide  Git doesn't ignore {repo / REPOSITORY}")


def set_up_single(repo):
    folder, title = repo / REPOSITORY, repo.name[0].upper() + repo.name[1:]
    write(folder / "README.md", SINGLE_README.format(title=title))
    write(folder / "backlog.md", "# Backlog\n")
    write_shared(folder, title)
    report_tracked(repo)


def set_up_project(root, name, repos, vscode):
    folder, title = root / PROJECTS / name, name[0].upper() + name[1:]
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
            for path in added.values():
                print("         " + row(path))
            print("to edit  add under Implementations in README.md: " + ", ".join(f"#### {a}" for a in added))
            if list(folder.glob("*.code-workspace")):
                print("to edit  add the repository to the .code-workspace file")
    write(folder / "README.md", README.format(title=title, rows="\n".join(row(p) for p in repos.values()),
                                               projects="\n\n".join(f"#### {a}" for a in repos)))
    write_shared(folder, title)
    for path in repos.values():
        write(root / path / REPOSITORY / "backlog.md", "# Backlog\n")
        write(root / path / REPOSITORY / "todo.md", "# Todo\n")
        report_tracked(root / path)
    if vscode:
        folders = [{"path": f"../../{p}", "name": a} for a, p in repos.items()] + [{"path": ".", "name": "_project"}]
        write(folder / f"{name}.code-workspace", as_json({"folders": folders, "settings": {}}))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--workspace", type=Path, default=Path.cwd())
    ap.add_argument("--project")
    ap.add_argument("--single", metavar="PATH")
    ap.add_argument("--vscode", action="store_true")
    ap.add_argument("repos", nargs="*", metavar="ALIAS=PATH")
    a = ap.parse_args()
    root = a.workspace.resolve()
    if not root.is_dir():
        raise SystemExit(f"{root} is not a folder")
    if a.single:
        if a.project or a.repos or a.vscode:
            raise SystemExit("--single takes one PATH and no other project options")
        repo = (root / a.single).resolve()
        if not (repo / ".git").exists():
            raise SystemExit(f"{repo} is not a git repository")
        if (repo / REPOSITORY / "todo.md").exists():
            raise SystemExit(f"{repo} has a todo.md, so it is part of a project with several repositories")
        set_up_single(repo)
        return
    if (root / ".git").exists():
        raise SystemExit(f"{root} is a repository; use the folder that holds the repositories, or --single")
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
