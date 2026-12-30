# Workspace

This folder holds several repositories and isn't one itself.
What is planned, decided and learned is in `.projects/<project>/` here for a project with several repositories, and in `<repo>/.project/` for what is only about one repository.
These folders are large: read only the files the `workspace` skill names, and the rest when the owner asks or the task needs it.

## Starting a session

This applies only when the session was started in this folder.
Skip it when you are a subagent.
A session started in a repository below works on that repository alone: use the `workspace` skill when the owner starts, resumes or wraps up work and the repository has a `.project` folder, and leave `.projects` alone unless the owner asks for it.

On the owner's first message:

- If it names a project in `.projects` or a repository with a `.project` folder, or clearly belongs to one, use the `workspace` skill to coordinate it.
- If it is about a repository without a `.project` folder, work in that repository directly.
- If it is a question or a task outside the projects, just do it.
- Otherwise list the folders in `.projects` and the repositories with a `.project` folder, and ask with the AskUserQuestion tool: resume one of the projects, or start a new one.
  Use the `workspace` skill for both.

## Rules and skills of a repository

Each repository keeps its own in `<repo>/CLAUDE.md`, `<repo>/CLAUDE.local.md` and `<repo>/.claude/skills/`.
They aren't loaded when a session starts here, so before a commit, a branch change or a release, read the matching `SKILL.md` of that repository.
