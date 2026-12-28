# Prompts for agents

An agent handed a part of the work sees its prompt and little else. Besides the task, the prompt says:

- **Where it works**: the absolute path of its worktree, and that it edits, commits and switches nothing in a main
  checkout; or the path of the checkout, where nobody else works in it.
- **What it must not touch**: no file of secrets read, printed, removed or overwritten; no environment it did not
  start itself stopped or recreated; no `git stash`, which every worktree of the repository shares.
- **How it commits**, where it does: its own finished work, the files staged by name, never past a hook that refuses.
- **What to do when it is stopped**: a hook or a permission that refuses is reported back, never worked around.
- **What it hands back, and where it stops**: what was done, how it was checked, and what was left undone.

An agent that starts others gets current first ([changes](../workflows/changes.md), "Getting current"); those working in
its checkout do not pull.
