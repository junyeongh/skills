"""Collect the messages of a workspace's sessions that the rationale doesn't cover yet.

Run it from the workspace folder, or name that folder with --workspace.

  python new_sessions.py --covered FILE              list sessions with new messages
  python new_sessions.py --covered FILE --out DIR    also write them as digest files into DIR
  python new_sessions.py --covered FILE --mark DIR   record the digest in DIR as covered

FILE is the JSON file that records how far each session was read.

--repo FOLDER limits the first two to one repository, and can be repeated.
Sessions started in the workspace folder itself are always included.
"""
import argparse, glob, json, os, re
from concurrent.futures import ProcessPoolExecutor

PROJECTS = os.path.expanduser("~/.claude/projects")
NOISE = re.compile(
    r"<(system-reminder|delta-environment|delta-thread-history|local-command[\w-]*)\b[^>]*>.*?</\1>", re.S)
COMMAND = re.compile(r"<command-name>(.*?)</command-name>", re.S)
ARGUMENTS = re.compile(r"<command-args>(.*?)</command-args>", re.S)
PART = 60_000


def answers(result):
    """What the user answered in AskUserQuestion; the log keeps it as a tool result, not as text."""
    given = result.get("answers") if isinstance(result, dict) and "questions" in result else None
    if not isinstance(given, dict):
        return ""
    return "\n".join(f"[question from Claude] {q}\n[answer] {a}" for q, a in given.items())


def typed(content):
    """A slash command as it was typed, or nothing if no text followed it."""
    name, arguments = COMMAND.search(content), ARGUMENTS.search(content)
    text = arguments.group(1).strip() if arguments else ""
    return f"{name.group(1).strip()} {text}" if name and text else ""


def read(path):
    title, messages = "", []
    for line in open(path, encoding="utf-8", errors="replace"):
        try:
            o = json.loads(line)
        except ValueError:
            continue  # a live session can end in a half-written line
        if o.get("type") in ("ai-title", "custom-title"):
            title = o.get("aiTitle") or o.get("customTitle") or title
        if o.get("type") not in ("user", "assistant"):
            continue
        if o.get("isSidechain") or o.get("isMeta") or o.get("isCompactSummary"):
            continue
        content = (o.get("message") or {}).get("content")
        if isinstance(content, list):
            content = "\n".join(b.get("text", "") for b in content if b.get("type") == "text")
        content = NOISE.sub("", content or "").strip()
        user = o["type"] == "user"
        if user and content.startswith(("<command-name", "<command-message")):
            content = typed(content)
        if user and not content:
            content = answers(o.get("toolUseResult"))
        if not content or content.startswith("<task-notification"):
            continue
        if not user and len(content) < 160:
            continue
        messages.append((o.get("timestamp", ""), "USER" if user else "CLAUDE", content))
    return path, title, messages


def in_scope(folder, root, repos):
    # Claude Code names a session folder after the start folder, with "-" for every other character.
    def under(path):
        name = re.sub(r"[^A-Za-z0-9]", "-", path).lower()
        return folder.lower() == name or folder.lower().startswith(name + "-")
    return any(under(os.path.join(root, r)) for r in repos) if repos else under(root)


def started_in(folder, root):
    return folder.lower() == re.sub(r"[^A-Za-z0-9]", "-", root).lower()


def collect(covered, root, repos):
    # A repository whose name starts with another's, such as shop and shop-web, must not match it.
    siblings = [d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d))]
    longer = [s for s in siblings if s not in repos and any(s.startswith(r + "-") for r in repos)]
    files = [f for d in glob.glob(PROJECTS + "/*")
             if started_in(os.path.basename(d), root) or in_scope(os.path.basename(d), root, repos)
             and not (longer and in_scope(os.path.basename(d), root, longer))
             for f in glob.glob(d + "/*.jsonl")]
    with ProcessPoolExecutor(4) as pool:
        sessions = [s for s in pool.map(read, files) if s[2]]
    sessions.sort(key=lambda s: s[2][0][0])
    ident = lambda path: os.path.splitext(os.path.basename(path))[0]
    # A forked session repeats the messages of the one it came from.
    seen = {(r, c) for p, _, ms in sessions for t, r, c in ms if t <= covered.get(ident(p), "")}
    result = []
    for path, title, messages in sessions:
        since, new = covered.get(ident(path), ""), []
        for t, role, content in messages:
            if t > since and (role, content) not in seen:
                seen.add((role, content))
                new.append((t, role, content))
        if new:
            result.append((ident(path), title, os.path.basename(os.path.dirname(path)), new))
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workspace", default=os.getcwd())
    ap.add_argument("--covered", required=True)
    ap.add_argument("--repo", action="append", default=[])
    ap.add_argument("--out")
    ap.add_argument("--mark")
    a = ap.parse_args()
    root = os.path.abspath(a.workspace)
    covered_path = os.path.join(root, a.covered)
    if not os.path.exists(covered_path):
        raise SystemExit(f"{covered_path} is missing; without it every session would count as new")
    for repo in a.repo:
        if not os.path.isdir(os.path.join(root, repo)):
            raise SystemExit(f"{repo} is not a folder in {root}")
    covered = json.load(open(covered_path, encoding="utf-8"))
    if a.mark:
        covered.update(json.load(open(os.path.join(a.mark, "pending.json"), encoding="utf-8")))
        with open(covered_path, "w", encoding="utf-8") as f:
            json.dump(covered, f, indent=2, sort_keys=True)
        print(f"{len(covered)} sessions covered")
        return
    sessions = collect(covered, root, a.repo)
    text, pending = "", {}
    for sid, title, project, new in sessions:
        safe = title.encode("ascii", "replace").decode()
        print(f"{sid[:8]} | {new[0][0][:16]}..{new[-1][0][:16]} | {len(new)} new | {project} | {safe}")
        pending[sid] = new[-1][0]
        text += f"\n######## SESSION {sid[:8]} | {title} | {project}\n"
        text += "".join(f"\n[{t[:16]}] {role}:\n{content}\n" for t, role, content in new)
    print(f"{len(sessions)} sessions, {len(text)} characters")
    if not a.out:
        return
    os.makedirs(a.out, exist_ok=True)
    if os.listdir(a.out):
        raise SystemExit(f"{a.out} is not empty; use a new folder")
    parts, current = [], ""
    for line in text.splitlines(True):
        if current and len(current) + len(line) > PART:
            parts.append(current)
            current = ""
        current += line
    parts += [current] if current else []
    for n, part in enumerate(parts, 1):
        with open(os.path.join(a.out, f"part-{n:02}.md"), "w", encoding="utf-8") as f:
            f.write(part)
    with open(os.path.join(a.out, "pending.json"), "w", encoding="utf-8") as f:
        json.dump(pending, f, indent=2)
    print(f"{len(parts)} files in {a.out}")


if __name__ == "__main__":
    main()
