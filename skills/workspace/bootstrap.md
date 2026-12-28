# Set up a workspace, project or repository

The owner decides how things are set up; this file makes sure nothing is forgotten and brings the answers that worked before.
There is no starter template for code: a repository's setup follows from the answers.

- **Set up a workspace:** a folder with repositories but no `CLAUDE.md` or `_projects`.
- **Create or change a project:** a project is one product with one or more repositories, and only a project with several gets a folder in `_projects`.
- **Set up or check a repository:** follow the steps at the end, then offer to add the repository to its project, if it belongs to one with a folder.

If the repositories already exist, start with the workspace and the project folder; the check comes after them, unless the owner asked for it first.

`<skill>/scripts/setup.py` writes the workspace and project files.
It never replaces a file that exists, and it lists what it created and kept.

## The workspace

1. Confirm the folder with the owner, unless they named it or the session was started in it.
   It is the folder that holds the repositories, not a repository itself; the script refuses one that is.
2. Run `python <skill>/scripts/setup.py --workspace <folder>`.
   It copies `<skill>/templates/workspace-CLAUDE.md` to `<folder>/CLAUDE.md`, byte for byte, and creates `_projects`.
   If it reports that an existing `CLAUDE.md` differs, show the owner the difference and ask.
3. `CLAUDE.md` tells sessions to use this skill, so the skill has to be available there: in `<folder>/.claude/skills/workspace`, or in `~/.claude/skills/workspace` for every folder.
   If it is in neither, offer to copy it.
4. Look at the repositories in the folder and offer to create a project for those that belong together.
5. Ask how agents may use Git in this workspace: what they may do on their own, and what only when asked.
   Give no suggestion, and write the answer in `<folder>/CLAUDE.local.md`, not in `CLAUDE.md` or this skill.
   Skip this if the file already covers it.
6. Tell the owner that `CLAUDE.md` is read from the next session started in that folder.

When the owner changes the workspace's `CLAUDE.md`, offer to change the template too, so that new workspaces get the same rules.

## The project folder

1. If the folder exists, show what it defines and ask what to change.
   For a new project, first ask whether it uses repositories that are already in the workspace, and list the ones without a project.
2. Agree on a short name, the repositories and a short alias for each.
   A go-ahead on these is enough to write the files.
   Set up a repository that doesn't exist yet first.
3. Ask with the AskUserQuestion tool whether to create a VS Code workspace, unless the folder already has a `.code-workspace` file.
4. From the workspace folder, run this with `--vscode` only on a yes:

   ```sh
   python <skill>/scripts/setup.py --project shop web=shop-web api=shop-api --vscode
   ```

   To add a repository to an existing project, run it with the new `alias=path` only.
   It adds the repository to `project.json` and creates its files, and says which files you still have to edit.
5. Fill in what each repository is in the table of `README.md`.
   Its Todo and Backlog follow the format in `coordinate.md`; suggest the stages, and fill them in once the owner agrees.
6. If a repository already has a backlog or todo list, ask whether to move it to `projects/<alias>/`.
   You may also fill the todos and backlogs and the Open section of `decisions.md` with what the repositories' own documents show; check it against the code, and tell the owner what you added.
7. Create this session's notes and its line in `sessions.md`, as `coordinate.md` describes under Begin, and record the owner's answers from this setup.
8. Offer to check each repository with the steps below, and name the topics it has no rules for yet, such as Git or releases.

## Repository steps

1. **Look first.**
   For an existing repository, read its build files, agent instructions, its skills in `.claude/skills`, ignore files and recent log, and note which questions are already answered.
   For a new one, ask what it is and which stack it uses, unless the owner said so.
2. **Ask.**
   Go through `<skill>/references/checklist.md` and give the owner every open question in one numbered list, each with the suggested answer where the checklist has one.
   Leave out questions that don't apply, and say which ones you left out.
   If more than about eight are open, offer to put them in a file, with an empty **Answer:** line under each, and ask where.
3. **Wait** for the answers.
   Change nothing before that; a suggested answer is not a decision.
4. **Show the plan:** the files to create or change, in order.
   Wait for a go-ahead.
5. **Set it up,** one topic at a time, and run the formatter, linter, build and tests that now exist.
6. **Report** what was set up, what was checked, and what is still open.

When checking an existing repository, stop after step 2 unless the owner asks for changes.
Look up a tool's current version and setup instead of writing them from memory.
When the owner's answer differs from a suggested one, ask at the end whether the checklist should change too.

## Where each answer is kept

The answers belong to the owner's repositories, never to this skill.
Keep every answer in one place, the first in this list that fits:

1. **Configuration,** when a tool can enforce it: formatter and linter settings, build files, ignore files.
2. **A skill of the repository** in `<repo>/.claude/skills/`, when it is a procedure or a convention with details, such as commits or releases.
   A convention shared by several repositories, such as commits, is copied into each one, so each can differ.
3. **`<repo>/CLAUDE.md` or `CLAUDE.local.md`,** when it is a short rule every session needs.
   Give each skill of the repository one line there that says when to use it.
   Use `CLAUDE.local.md` for what only concerns the owner's own agents; it isn't committed.
   Both go in the root of the repository: a `CLAUDE.local.md` inside another folder of the repository, such as `.claude/`, isn't loaded at the start.
4. **The repository's todo or backlog,** when it was put off: `todo.md` or `backlog.md` in `_projects/<project>/projects/<alias>/`, or the place the owner chose for a repository without a project folder.

Don't save the answers to auto memory.
It is written by the agent, stays on one computer, and the owner doesn't review it, so a rule there can drift from the written one unnoticed.
