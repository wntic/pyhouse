# Releasing

The catalogue is subject to `python-versioning` like anything else it ships, and its eight version
fields — one per plugin, plus the marketplace — are what that skill calls **members versioning
independently**: each plugin is installed on its own, so each manifest carries its own number, and
they are not expected to match. Read the current numbers from the manifests themselves; this file
does not restate them, because a restated number is the first thing to go stale.

**One bump per plugin per release, never per commit.** A plugin's next number is the strongest change
to it among the commits since the last tag — three `feat` commits in one release are one minor bump,
not three. Bumping as each commit lands inflates the number past what was ever released, and leaves
versions that no tag ever carried.

What moves a plugin's number:

- **Major** — a skill removed or renamed, a rule reversed, or a plugin's prefix set changed. Anything
  that breaks a project already carrying the catalogue.
- **Minor** — a skill added, or an existing one's scope widened. The common case, and what a new skill
  takes: it adds to the surface without changing what is there.
- **Patch** — a correction inside a skill that changes no obligation: a typo, a dead reference, a
  template whose imports did not resolve.

**While a number is below 1.0.0, a major change bumps its minor.** `python-versioning` rule 9: `0.y.z`
withholds the compatibility promise, and reaching 1.0.0 is the act of making it — a decision for the
maintainer, never a consequence of one breaking commit.

The marketplace's own number moves whenever a plugin's does — by a minor when any plugin moved by a
minor or more, by a patch when every plugin that moved only patched — because the tag names it and a
tag is never reused.

**The commit type already decided this.** Commits here are Conventional Commits 1.0.0, whose
`feat` / `fix` / `BREAKING CHANGE` map onto the three rows above, so the next number is read off
the commits since the last tag rather than argued about at release time. `/release` (in
`pyhouse-git`) does that arithmetic and proposes the numbers; cutting one is still the maintainer's
call. The type table and the scope vocabulary are in `.claude/commands/commit.md` step 4; they are
not repeated here.

**Tags are the repository's, not the plugin's.** One artifact ships all seven plugins together, so the
tag names the marketplace version — `v0.4.0`, with the `v` on the tag and never in a manifest. A tag
is immutable: a correction is the next number, never a moved tag.
