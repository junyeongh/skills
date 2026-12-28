# Workspace

This folder holds several repositories and isn't one itself.
A project with several repositories is described in `_projects/<project>/`; a project with one repository has no folder there.

## Starting a session

This applies only when the session was started in this folder.
Skip it in a repository below, and when you are a subagent.

On the owner's first message:

- If it names a project in `_projects`, or clearly belongs to one, use the `workspace` skill to coordinate that project.
- If it is about a repository with no project folder, work in that repository directly.
- If it is a question or a task outside the projects, just do it.
- Otherwise look at `_projects` and ask with the AskUserQuestion tool: resume one of the projects, or start a new one.
  Use the `workspace` skill for both.

## Rules and skills of a repository

Each repository keeps its own in `<repo>/CLAUDE.md`, `<repo>/CLAUDE.local.md` and `<repo>/.claude/skills/`.
They aren't loaded when a session starts here, so before a commit, a branch change or a release, read the matching `SKILL.md` of that repository.
