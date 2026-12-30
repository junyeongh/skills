---
name: workspace
description: Run the work on one git repository, with its plans and notes in `.project`, or on a workspace, a folder that holds several repositories, with the projects that span them in `.projects`. Use it when the owner wants to set up either folder; starts, resumes or wraps up work on a project, asks what is open in one, or wants something changed in its repositories; creates a project or adds a repository; sets up a new repository, or asks what one still lacks; or asks to update, review, clean up or archive their rationale notes (also called learnings or takeaways), even if they don't name this skill.
---

# Workspace

A workspace is a folder that holds the owner's repositories; a single repository can be worked on by itself in the same way.
Read the file for the task before starting, and only that one:

| The owner wants to | Read |
| --- | --- |
| Set up a folder as a workspace, create a project, or set up or check a repository | [bootstrap.md](bootstrap.md) |
| Start, resume or wrap up work on a project, or change something in its repositories | [coordinate.md](coordinate.md) |
| Update, review, clean up or archive the rationale: what they learned, and why things are the way they are | [rationale.md](rationale.md) |

If the skill was started without a task, look for project folders and ask which of these is wanted.
In a repository without `.project`, or a workspace folder without `.projects` or `CLAUDE.md`, offer to set it up.

`<skill>` in these files is the folder of this `SKILL.md`.
Run the commands from the folder that holds the repositories, unless the text says otherwise.

## Layout

Where a session starts decides what it works on, and `<project folder>` in these files is where the plans and notes for that are:

- **in a repository:** that repository alone, with `<repository>/.project/`
- **in the workspace folder:** a project with several repositories, with `<workspace>/.projects/<project>/`, or one repository the owner names, with its `.project/`

```
<workspace>/
├── CLAUDE.md                    what every session started here needs to know
├── .projects/<project>/         a project with several repositories
│   ├── project.json             the repositories; paths are relative to the workspace
│   ├── <project>.code-workspace optional, for VS Code
│   ├── README.md                links, the plan by stage (Todo) and the Backlog
│   └── (the files both have, below)
└── <repository>/                each with its own CLAUDE.md, CLAUDE.local.md and .claude/skills/
    └── .project/                what is only about this repository
        ├── todo.md              what is planned, if the repository is part of a project in .projects
        ├── README.md            otherwise: links and the plan by stage (Todo), with the details
        ├── backlog.md           what may come later
        └── (the files both have, below)

The files both have; a repository that is part of a project gets them when there is something to put in them:
├── decisions.md                 open questions for the owner, then what was settled
├── sessions/
│   ├── sessions.md              a list of the sessions, with links to their notes
│   └── session-<first 8 of ID>/
│       └── notes.md             goal, what is open, what the session works on, what was done, decisions
└── rationale/                   why things were chosen and what they mean; only rationale.md writes here
```

What concerns several repositories goes in `.projects/<project>/`, and what concerns one goes in its `.project/`.
A repository's todo and backlog are always in its own `.project/`, so sessions in both places use the same ones.
Whether Git ignores the `.project` folders is the owner's choice.
If it does, searches skip them, so open their files by path; worktrees and cloud sessions don't have them, and `git clean -x` deletes them.
This skill doesn't choose a place for other private or personal files: look in the `CLAUDE.md` and `CLAUDE.local.md` of the repository or the workspace, and ask if they don't say.

## What to read

The project folders grow with every session, so reading them whole would fill the context before the work starts.

- At the start, read only what `coordinate.md` lists under Begin.
- Open the backlog, settled decisions, older notes and other documents only when the task needs them or the owner asks.
  Search for the part that matters, with the path of the folder, instead of reading whole files.
- Don't read a `rationale/` folder unless the owner asks about it, and then only the entries that matter.
  Only updating the rationale reads more, as `rationale.md` describes.
- In a session started in a repository, don't read `<workspace>/.projects/` unless the owner asks.
  If the work would change something outside the repository, or something other repositories rely on, such as an API, stop, say so, and let the owner decide whether to continue from the workspace folder.
- Give an agent the paths and sections it needs, not the whole folder.

## Rules for every task

- Git and releases follow the owner's written rules, in the `CLAUDE.md`, `CLAUDE.local.md` and skills of the repository or the workspace; this skill has none of its own.
  Where they don't cover something, ask before doing it, and offer to write the answer down as `bootstrap.md` describes.
- Show the difference and ask before replacing an instruction file, a skill or a workspace file that already exists.
- A todo holds what is planned, a backlog what may come later, and the session notes what the session works on.
  Add, move or remove items only when the owner agrees.
- Write an answer in `decisions.md` only when the owner gave it.
