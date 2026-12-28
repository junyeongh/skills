# Checklist

Each topic has the questions to ask and, where there is one, the answer to suggest.
The suggestions are what the owner chose in earlier projects; they may choose differently for each one.
Where a skill is to be adapted, take it from the closest repository in the workspace that has one; if none has, write it from the answers.

## 1. Purpose and stack

- What is it, who uses it, and what is out of scope?
- Which language, framework and package manager?
- Is there a risky unknown to try first?
  Suggest trying it in a separate experiment repository, so its shortcuts aren't copied into the project.

## 2. Folder structure

- What are the features, and what do they share?
  Suggest one folder per feature, all with the same shape: the screen, its `components/` and its `logic/`.
- Which way may imports go?
  Suggest one way, `app -> feature -> ui + data`, where a feature never imports another feature.
- Suggest creating a folder when its first file exists, not before.
- For a web app, suggest page-based routing, so the address leads to the file.
- For Rust, ask whether a part needs its own crate; suggest one only when the compiler should enforce the boundary.

## 3. Formatter and linter

| Stack | Used so far |
| --- | --- |
| TypeScript | oxfmt and oxlint |
| Kotlin | ktlint through Spotless, 4 spaces, 120 characters |
| Rust | rustfmt with its defaults, and clippy |

- Which tools and which settings?
- Where do they run?
  Local commands, a Git hook, a CI workflow, or several of these?
  A hook in `.git/hooks` isn't tracked, so a new clone doesn't have it.
- Limit the formatter to the source folders, so it can't rewrite worktrees inside the repository.

## 4. Comments

- Suggest that a comment says only what the code can't: why, a hidden constraint, or a workaround.
- Adapt an existing `code-comments` skill.

## 5. Git

Workflows differ, so ask these without suggesting an answer.
If another repository in the workspace has its own rules or skills for this, show them and ask whether to use the same.
Write the answers as skills of the repository, such as `commit` and `branching`, or as a line in its `CLAUDE.md` or `CLAUDE.local.md` when a line is enough.

- What does a commit message look like, and what goes in one commit?
- Are commits signed, and what should an agent do when signing fails?
- Which branches are there, what is each for, and how does work get from one to the next?
- Do agents work in the main checkout or in separate worktrees?
- What may an agent do on its own, and what only when asked: commit, merge, push, tag, create a remote repository?

## 6. Versions and releases

Ask these without suggesting an answer too, and look for existing rules in the same way.

- Will it be released, and how is it installed?
- Which version scheme, where does the version live, and who decides the next one?
- What are the steps of a release, and which of them may an agent do?
  If there are several, offer to write them as a skill of the repository, such as `bump-version`.
- For an installed app, do development builds need their own identity and data?
- For an app that needs a signing key, where is the key backed up?

## 7. Data

Only for a project that stores data.

- Suggest separate files for settings, which the person chooses, and state, which the app remembers.
- Could it sync later?
  If so, suggest ids made on the device, deletion markers, order kept as strings, and a time zone on calendar times.
- Which choices can't be undone after the first real data, such as its location or database names?

## 8. Agent instructions and local files

- Which rules does every session need?
  Keep them short and point to the skills.
- Are the skills and instructions committed, or local?
  Local files have no backup.
- Where do private documents go, and the backlog if the repository has no project folder?
  Ask without suggesting a place, write the answer in `CLAUDE.local.md`, and make sure private files are ignored by Git.
- Which files must never be committed: keys, `.env` files, private documents?

## 9. Testing

- What must an agent run before saying it is done?
- What does only the owner test?
  Suggest that the agent never drives the desktop, and gives a numbered list of manual checks instead.
- For a released app, suggest opening the release build before it is published.

## 10. License, policies and security

Ask which license and which policies without suggesting an answer; offer to compare the options.

- Is the repository public, or may it become public?
  If so, suggest checking its whole Git history for secrets and private notes first.
- Which license does it get, if any, and does the build file, such as `package.json`, say the same?
- For something that is shipped: which notices do its libraries, fonts and icons require, and where does the app show them?
- Will it store data about other people?
  If so, who writes and approves the privacy policy and the terms, what happens to the data when an account is deleted, and what must be ready before the first other person joins?
- Does it need a security review, by whom, and before which stage?
  Suggest one before other people's data is stored.
