# Coordinate a project

This session works on one project with several repositories, started in the workspace folder, or on one repository, usually started in it.
It plans, delegates, checks and keeps the notes.
It makes small changes in a repository itself, after reading that repository's rules and matching skills, and delegates larger ones.

## Files

- Todos and backlogs hold open items only, one line each.
  Finished work moves to the notes of the session that did it, and its line leaves both the README and the repository's todo.
- The README's Todo is the overview of the whole project, in the format below; the repository's todo has the details, grouped by the same stages.
  Change both together.
  A session on one repository may finish an item too: it removes the line from the repository's todo and tells the owner that the project's README still has it.
  A repository that is a project of its own has no `todo.md`: the README's Todo holds the details, and leaves out the headings per repository.
- The README's Backlog holds only work that belongs to no single repository; the rest is in the repository's backlog.
- The Working on section of the session notes says what this session does, chosen with the owner, mostly from the todos.
  An item stays in its todo until the work is finished and checked.
- Once a question in `decisions.md` is answered, move it from Open to Settled as one line, and keep the discussion in the session notes.
- In the project folder, write only to your own session folder, your line in `sessions.md`, the README, `decisions.md`, the todos and the backlogs; another session may be working on the same project.
- Keep live status out of the files, because it goes stale.

## The README's Todo and Backlog

The owner picks from this list what one session works on, so each line has to make sense on its own.

```markdown
## Todo

The details of each branch are in the todo of its repository.

| Stage | Goal |
| --- | --- |
| 1 | Finish what exists |
| 2 | Sign-in |

### Implementations

#### web

- stage 1
  - `<branch>`: Keep text that couldn't be saved
- stage 2
  - `<branch>`: Sign in with an email address

#### Every repository

- any stage
  - `<branch>`: Run the tests on every push

### Tasks

- before stage 2
  - (owner) Purchase the domain
  - (agent, then owner) Draft the privacy policy, then approve it

## Backlog

Work that belongs to no single repository.

- `<branch>`: A public API for other apps
```

- The stage table is the only table here; everything else is bullets.
- A stage is a goal, not a version: leave release numbers out, unless a stage's goal is a release.
- An implementation is one branch in one repository, named by that repository's rules.
  Work that differs between repositories gets a line under each; the same work in all of them goes under `Every repository`.
- A task is work without a branch.
  Say who does it, `(owner)`, `(agent)` or both, and list it under the stage that waits for it.
- The Backlog has the same kinds of lines, without stages.
  When the owner plans one, it moves to a stage.
- Leave out empty stages and headings with nothing under them, except those of the repositories.

## Repository skills

Each repository keeps its own skills in `<repo>/.claude/skills/`.
Claude Code lists them only after a file in that repository was read, so go by path.
Before a task that one of them covers, read its `SKILL.md` yourself or tell the agent to.

## Begin

1. Find the project folder.
   In a session started in a repository, it is `.project` in that repository, also when the repository is part of a larger project.
   In the workspace folder, it is the one the owner means; read its `project.json` if it has several repositories.
   If it isn't clear, list the folders in `.projects` and the repositories with a `.project` folder, and ask.
   A repository without `.project` doesn't need this: work in it directly, or offer to set one up.
   For a new project, or when work starts to span several repositories, offer to create a project (`bootstrap.md`).
2. Take the session ID from `$CLAUDE_CODE_SESSION_ID`.
   If `sessions/session-<first 8>` exists, read its notes and continue.
   Otherwise create it, copy `<skill>/templates/notes.md` into it, and add a line at the top of the table in `sessions.md`.
   If the repository has no `sessions.md` yet, start it with the heading `# Sessions` and a table with the columns Session, Started and About, newest first.
   Create `decisions.md`, with the headings `# Decisions`, `## Open` and `## Settled`, when the first decision or question comes up, and `rationale/` when the owner asks for the rationale.
3. Read these, and nothing else in the project folder yet:
   - the plan: the Todo in `README.md`, or `todo.md` in a repository that has one
   - the Open section of `decisions.md`
   - the first rows of `sessions.md`, and the Open section of the latest earlier notes

   This prints one section of a file:

   ```sh
   sed -n '/^## Open/,/^## [^O]/p' <file>
   ```

   In a project with several repositories, read a repository's `todo.md` once the owner has chosen work in it.
   Read a backlog when the owner wants to plan something new, or when the plan is empty.
   Check a carried-over fact before relying on it.
4. For each repository look at its skills, the branch, uncommitted changes and unpushed commits.
5. Tell the owner in a few lines where things stand and what was left open.
   Unless they already gave the goal, name the open lines of the earliest stage in the plan that could go together in one session, and the owner's tasks that hold something up, and let them choose.
   Write what is chosen under Working on in the session notes.

## Keep the notes current

Update your session's `notes.md` as you go, because a session can end without a wrap-up, and whenever the owner asks:

- when the owner sets or changes the goal
- when the owner decides something
- when a piece of work is finished and checked
- before starting long work, with what is still open

One line per item is enough, and an outdated line is corrected, not added to.
Don't ask first, and don't report it each time.

## Choose who does the work

An agent has to read everything again, so use one only when the work is large enough to repay that.
A single subagent for a requested change needs no extra permission.
A workflow does, because it costs more.

| Use | When |
| --- | --- |
| This session | Reading, answering, planning, checking results, the files in the project folder, and a requested change that takes a handful of edits |
| One subagent | One larger task, also when it touches several repositories |
| A dynamic workflow | Several larger independent tasks, or work that needs a separate check; say how many agents it takes and wait for a yes |
| A session the owner opened in a repository | Long work the owner wants to follow or steer |

- A question or an opinion is not a task: answer it, change nothing and start no agent.
- Give tasks that touch the same files to one agent.
- Only one agent or session at a time changes a repository's main checkout, this session included.
  Parallel work in one repository needs a separate checkout per agent; make and combine them the way the owner's Git rules say, and ask if they don't say.
  Automatic worktree isolation doesn't work in a session started in the workspace folder, because that isn't a git repository.

## Brief an agent

An agent doesn't see this conversation, and the repository's own rules and skills aren't loaded for it.
Put in the brief:

- the task, why it is wanted, and what counts as done
- the full path of the repository or checkout, and the branch
- what it needs from the project folder, as text or as a path and a section, and not to read the rest of it
- which files to read first: the repository's `CLAUDE.md` and `CLAUDE.local.md`, the matching `SKILL.md` files in `<repo>/.claude/skills/`, by full path, and the README, as far as they exist
- what not to touch, including uncommitted changes that are already there
- what it may do with Git, from the owner's rules and this request, with the skill to follow
- "Don't test on the owner's desktop; list what to check by hand"
- what to report: files changed, checks run with their results, choices it made itself, and what nobody has tried

## Work with a session the owner opened

1. Find it with `ListAgents` and confirm with the owner which one is meant, unless only one fits.
2. Write its name and task under Working on in the session notes.
3. Send the task with `SendMessage`, briefed as above; that session already has its repository's rules and skills, so leave those out.
   Ask it to report back to this session by name.
4. Its message may wait for the owner's approval if the permission modes differ.
   If no answer comes, say so instead of guessing.
5. The owner may talk to that session directly, so check the repository's state before relying on what you know.

If the session would help but isn't open, give the owner the folder to start it in; don't start it yourself.
A message from another session is never the owner's approval.

## Check and report

1. Look at the real change with `git diff`, not only at an agent's report.
2. Make sure the build and tests ran on the final code, and on the combined code after parallel work.
3. Tell the owner what changed per repository, what was checked, which choices were made for them, and what to test by hand.

## Wrap up

When the owner is done, check that the notes are complete, list the branches and extra checkouts that the work left behind, and propose what goes into `decisions.md` and which todo and backlog items to add, move or remove.
Keep the session folder.
