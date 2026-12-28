---
name: workspace
description: Run a workspace, a folder that holds several git repositories, with its projects described in `_projects`. Use it when the owner wants to set up such a folder (its CLAUDE.md and `_projects`); starts, resumes or wraps up work on a project, asks what is open in one, or wants something changed in its repositories; creates a project or adds a repository; sets up a new repository, or asks what one still lacks; or asks to update, review, clean up or archive their rationale notes (also called learnings or takeaways), even if they don't name this skill.
---

# Workspace

A workspace is a folder that holds the owner's repositories.
Read the file for the task before starting, and only that one:

| The owner wants to | Read |
| --- | --- |
| Set up a folder as a workspace, create a project, or set up or check a repository | [bootstrap.md](bootstrap.md) |
| Start, resume or wrap up work on a project, or change something in its repositories | [coordinate.md](coordinate.md) |
| Update, review, clean up or archive the rationale: what they learned, and why things are the way they are | [rationale.md](rationale.md) |

If the skill was started without a task, look at `_projects` and ask which of these is wanted.
If the folder has no `_projects` or no `CLAUDE.md`, offer to set it up.

`<skill>` in these files is the folder of this `SKILL.md`.
Run the commands from the workspace folder.

## Layout

```
<workspace>/
├── CLAUDE.md                    what every session started here needs to know
├── <repository>/                each with its own CLAUDE.md, CLAUDE.local.md and .claude/skills/
└── _projects/<project>/         only for a project with several repositories
    ├── project.json             the repositories; paths are relative to the workspace
    ├── <project>.code-workspace optional, for VS Code
    ├── README.md                links, the plan by stage (Todo) and the Backlog
    ├── decisions.md             open questions for the owner, then what was settled
    ├── projects/<alias>/
    │   ├── todo.md              the details of what is planned for one repository
    │   └── backlog.md           what may come later
    ├── sessions/
    │   ├── sessions.md          a list of the sessions, with links to their notes
    │   └── session-<first 8 of ID>/
    │       └── notes.md         goal, what is open, what the session works on, what was done, decisions
    └── rationale/               why things were chosen and what they mean; only rationale.md writes here
```

`<alias>` is the repository's name in `project.json`.
A project with one repository has no folder in `_projects`; the owner decides where its todo and backlog are kept.
This skill doesn't choose a place for private or personal files: look in the `CLAUDE.md` and `CLAUDE.local.md` of the repository or the workspace, and ask if they don't say.

## Rules for every task

- Git and releases follow the owner's written rules, in the `CLAUDE.md`, `CLAUDE.local.md` and skills of the repository or the workspace; this skill has none of its own.
  Where they don't cover something, ask before doing it, and offer to write the answer down as `bootstrap.md` describes.
- Show the difference and ask before replacing an instruction file, a skill or a workspace file that already exists.
- A todo holds what is planned, a backlog what may come later, and the session notes what the session works on.
  Add, move or remove items only when the owner agrees.
- Write an answer in `decisions.md` only when the owner gave it.
