---
description: Install the commit-msg hook that rejects a commit message which is not Conventional Commits, either shared with the repository or local to this clone
argument-hint: "[shared | local]"
---

Install `${CLAUDE_PLUGIN_ROOT}/git-hooks/commit-msg` into the current repository so a malformed
commit message is refused at commit time rather than found later.

## 1. Check the ground

- Not a git repository (`git rev-parse --git-dir` fails) → say so and stop.
- **A `commit-msg` hook already exists** at the destination → show it and ask before replacing. Do not
  overwrite a hook someone wrote. If it is this same file, say so and do not copy it again; where
  `core.hooksPath` is unset, still point it at the file's directory, and go on from step 3: what enables
  it in other clones may still be missing.
- **`core.hooksPath` is already set** (`git config --get core.hooksPath`) → name it, and do not change
  it: another tool or a teammate owns that setting, and repointing it silently disables every hook
  already there. Offer to install into that directory instead. Where a hook manager owns it and
  regenerates its files (husky, for one), a copy placed there is overwritten — add the hook through the
  manager's own configuration, calling this file, and say so.
- **Hooks already in the clone's own hooks directory** (`git rev-parse --git-path hooks`, ignoring
  `*.sample`) while `core.hooksPath` is unset → the shared install silences them, because git then
  reads only `.githooks/`. Name them; where a manager wrote them (pre-commit, for one), add this hook
  through its configuration as above, or install local.

## 2. Choose where it goes

`$ARGUMENTS` picks one; when empty, **recommend shared** and say why in one line.

**shared** — `.githooks/commit-msg`, tracked in the repository, with `core.hooksPath` pointing at it.
Only where `core.hooksPath` is unset; otherwise install into the directory it already names (step 1):

```
mkdir -p .githooks
cp "${CLAUDE_PLUGIN_ROOT}/git-hooks/commit-msg" .githooks/commit-msg
chmod +x .githooks/commit-msg
git config core.hooksPath .githooks
```

The hook is reviewed and versioned like anything else, and everyone gets the same one. **Say the
catch plainly: `core.hooksPath` is per-clone configuration, and no clone enables a tracked hook by
itself, so every other clone needs that last command once.** Step 3 puts it where each will run.

**local** — the clone's own hooks directory, this clone only, nothing tracked. Ask git where that is
rather than assuming `.git/hooks`: in a linked worktree or a submodule `.git` is a file, not a
directory, and where `core.hooksPath` is set the answer is that directory:

```
hooks=$(git rev-parse --git-path hooks)
mkdir -p "$hooks"
cp "${CLAUDE_PLUGIN_ROOT}/git-hooks/commit-msg" "$hooks/commit-msg"
chmod +x "$hooks/commit-msg"
```

Right for trying it out, or for a repository whose convention is not settled. It protects one person.

## 3. Enable it in every clone

Shared only. A hook nobody enabled protects nobody, and a repository may have no setup script or task
runner yet to carry the command, so put it in two places that need neither:

- **Every Claude Code session** — a `SessionStart` hook in the project's `.claude/settings.json` that
  sets the path in the clone the session opens. It sets it only where nothing has set it and the
  clone's own hooks directory holds nothing but samples, so a value another tool or a person chose is
  never repointed and no hook of the clone is silenced. Otherwise it prints one line saying why the hook
  does not run there, which the session reads and passes on to the person:

  ```json
  {
    "hooks": {
      "SessionStart": [
        {"hooks": [{"type": "command", "command": "cd \"$CLAUDE_PROJECT_DIR\" 2>/dev/null && git rev-parse --git-dir >/dev/null 2>&1 || exit 0; [ -n \"$(git config --local --get core.hooksPath)\" ] && exit 0; p=$(git config --get core.hooksPath); if [ -n \"$p\" ]; then echo \"core.hooksPath is $p, set outside this clone, so .githooks/commit-msg does not run here\"; exit 0; fi; h=$(git rev-parse --git-path hooks); if ls \"$h\" 2>/dev/null | grep -qv '\\.sample$'; then echo \"core.hooksPath left unset: $h holds this clone's own hooks, so .githooks/commit-msg does not run here\"; else git config core.hooksPath .githooks; fi"}]}
      ]
    }
  }
  ```

  Merge it into the file, creating it where there is none, keeping every other key and every hook
  already there; an entry already
  running this command stays as it is. A `.claude/` that git ignores carries it to no one else — say
  so.
- **Everyone else** — the command, one line, where a contributor reads how to start working on the
  repository: that section of `README.md` or `CONTRIBUTING.md`, else a short section at the end of
  `CONTRIBUTING.md` where it exists, else of `README.md`. Where neither file exists, write none and say
  so.

Where the repository already has a setup script, or a task-runner target its contributors run to set
up, that runs the command too, and the line names it instead; where it has neither, add none. Where
the hook lives in a directory other than `.githooks`, both name that directory. Where a hook manager runs it (step 1), the contributor's step is
the manager's own install command: the README names that, and no `SessionStart` hook is written.

## 4. Prove it runs

Do not report success on a copy. Have **git** run the hook — not the file run by hand, which proves
the file and not that git finds it — against a message it must accept and one it must reject, and show
both results. `git hook run` (git 2.36 and later) runs it exactly as a commit would:

```
check=$(mktemp)
printf 'feat: add the thing\n' > "$check"
git hook run commit-msg -- "$check" ; echo "exit=$?"     # expect silence and exit=0
printf 'not a conventional subject\n' > "$check"
git hook run commit-msg -- "$check" ; echo "exit=$?"     # expect the hook's refusal and exit=1
rm -f "$check"
```

The accepted message comes first because it separates the two failures: a non-zero exit on it, with
`cannot find a hook named commit-msg`, means git is not reaching the file — it is not executable (git
says it was ignored), or `core.hooksPath` points somewhere else. Before git 2.36, run the file at the
path git resolves, `"$(git rev-parse --git-path hooks)/commit-msg" "$check"`: it proves the location
git reads, and a missing executable bit shows as exit 126, not as a pass.

## 5. Report

Say where it went, whether it is tracked, and what step 3 wrote where — and that a contributor who
commits before opening a Claude Code session in the clone runs the README's command once. Then name the
two ways out, because a hook that cannot be bypassed gets deleted rather than fixed:

- `git commit --no-verify` skips it for one commit.
- Deleting the file removes it — and `git config --unset core.hooksPath` as well, only where this
  install is what set it, together with the `SessionStart` entry and the README line step 3 wrote.

## Optional settings

Mention these only if asked, or if the repository obviously wants one:

```
git config pyhouse.commit.types "feat fix docs refactor perf test build ci style chore"
git config pyhouse.commit.maxSubject 72
```

Without a `types` list the hook accepts any type, which is what the specification allows — `feat` and
`fix` are the only two it mandates — and in any case, since it treats nothing but `BREAKING CHANGE` as
case-sensitive (item 15); a list is matched the same way. Set the list when a project wants its
vocabulary closed; leave it unset when it does not. A casing the repository has settled is
`git-commit-message` rule 7's, not the hook's.

## What this does not cover

The hook validates commits written in this clone. **If the project squash-merges, the message that
reaches the mainline is the request's title, which no local hook sees** — that check belongs in
CI or in the forge's own settings. Say so when installing into a repository that squashes, rather
than leaving the impression that the mainline is now guarded.

- **A cleanup mode given on the command line, and a comment character other than `#`.** The hook
  reads which lines git keeps from `commit.cleanup` and from whether an editor ran; a `--cleanup`
  flag and a non-`#` `core.commentChar` are invisible to it. Set `commit.cleanup` rather than passing
  `--cleanup`, and leave the comment character at `#`.
- **Body and footer width** (`git-commit-message` rule 7). It is left to the writer: a pattern
  match cannot tell a prose footer, which wraps, from a trailer, which stays whole.
