# A change

## Its branch

Every change is made on a branch of its own. Where several sessions, agents or people work on one machine, each change
also has a worktree of its own, made before the first edit, and the main checkouts, this repository's and each clone in
`repos/`, stay on their default branch: nothing is edited or switched in them, and nothing is committed but the landing
of a branch. One found otherwise holds somebody's work: leave it as it is and say so. Someone alone in their clone needs
only the branch.

```
scripts/workspace.py worktree <branch>           # this repository, with every part that lives in it
scripts/workspace.py worktree <branch> <part>    # a part in a repository of its own
```

- The worktree has none of the files git ignores. Copy in the env files the work needs; when the work adds a key, tell
  the person whose files they are, who adds it to the main checkout's.
- Never `git stash`: every worktree of a repository shares one stash. Commit unfinished work on the branch.
- Stage files by name, never everything: someone else may be working in the same tree.
- An agent handed a part of the work is told all this in its prompt ([conventions/agents](../conventions/agents.md)).

Once the branch has landed, `scripts/workspace.py worktree-remove <branch> [part]` removes the worktree. It refuses
while uncommitted work is inside, and names the ignored files that would go with it.

## Getting current

Others change this repository while you work. Fetch at the start, before each new piece of work, and before editing a
file others edit; then:

- **On the default branch, with nothing uncommitted**: fast-forward, which `scripts/workspace.py pull` does here and in
  the clones, and read again what changed of the files you rely on.
- **On another branch, or in a worktree**: read what came in, `git log HEAD..origin/<default branch>`, and a file's
  current text with `git show origin/<default branch>:<path>`. Merge it into your branch when it touches what your
  change touches or relies on.
- **With uncommitted changes**: read what came in the same way. Commit first if it has to be merged. In a main
  checkout others work beside, the changes are somebody else's: leave them.
- **A conflict over what someone else wrote** is not settled by dropping a side: keep both where they agree, and ask the
  person where they contradict. Never get current by a stash, a hard reset or a force push.
- **The fetch failed**: say so, and go on from the local copy as possibly out of date.

## Across parts

1. **Decide once.** A change to a contract, or one that needs several parts, is a
   [decision record](decisions.md) here; the parts link to it rather than restate it.
2. **Describe it whole.** One text says why, what each part changes and must leave alone, and in what order. Whoever
   works on one part reads all of it and does only that part.
3. **Give each part its share the way its owner takes it.** Where `parts.toml` says someone else lands a part's changes,
   prepare the change for them or ask them.
4. **Land in the order of dependence.** One commit can change several parts of one repository at once, but parts that
   are released apart still meet each other's old version while they run. So a provider accepts both the old form and
   the new until every consumer has moved. A consumer in another repository is built from the agreed contract, but lands
   only against what the provider has released, never against its branch. For a message its receivers cannot read yet the
   order turns: they land first.
5. **Update what this repository says as part of the same work**: the contracts, the system map, the environments, and a
   task for whatever is left to someone else.
