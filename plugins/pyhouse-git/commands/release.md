---
description: Propose the next version from the commits since the last tag — per member, where a repository versions several independently — and only on an explicit yes write the one release commit and tag it
argument-hint: "[nothing, or a version to release as instead of the proposed one]"
---

Propose a release from the history, and cut it only when the person running this says so.

**This command decides nothing on its own.** The `git-commit-message` skill makes every commit's type
a record of which release that change earned, so the next number is arithmetic on the history, and
the arithmetic is all this command does unasked. *Whether* to release is not in the history. It is
the person's call every time, and a release is irreversible once its tag is pushed. Never run this
because a task looks finished: an agent may suggest a release and never cut one.

## 1. Read the repository's own release rules first

Look for how this repository says it releases — a `## Releasing` section in `CLAUDE.md`, a
`RELEASING` or `CONTRIBUTING` file, a release tool's configuration. Wherever it states a rule this
command also has a default for — how a break is numbered below 1.0.0, what an aggregate version
follows, how a tag is spelled — **the repository's rule wins.** Say which rules you followed and where
you fell back on a default below.

## 2. Stop on any of these

- **Uncommitted changes** → stop. The release commit must contain the release and nothing else.
- **Not on the branch releases are cut from** → stop. It is the mainline (`git-branching` rule 1), as
  the repository records it — or, for a fix to a version other than the latest, that version's
  maintenance branch (`git-branching` rule 8); where nothing records it, ask.
- **Behind the remote** after `git fetch` → stop. A release cut from a stale branch omits what landed.
- **`git fetch` fails** → stop and say so. An unreachable remote is not an up-to-date one; go on only if
  the person says to, and say in the proposal that the remote was not checked.
- **The tag the proposal would create already exists** → stop. A tag is immutable; the correction is
  the next number, never a moved tag.

## 3. Find the range

**The tags' spelling comes first**, because it decides which tag is the last release. Follow the
repository's existing tags. Where it has none, the default is the one this command takes and says it
took: one `v<version>` tag where one artifact ships every member — a single distribution, or several
members shipped together under an aggregate version the tag names — and one `<member>-v<version>` tag
per member where members are released separately.

`git describe --tags --abbrev=0 --match '<release tag pattern>'` names the last release. The pattern is
the repository's own tag spelling with the version replaced by `[0-9]*` — `'v[0-9]*'` for `v<version>`,
`'[0-9]*'` for bare numbers, `'<member>-v[0-9]*'` once per member under per-member tags. It is not
optional: without it the nearest tag of any kind is taken, and a deploy or environment tag pushed after
the release becomes the start of the range. **No tag at all is a first release**: propose nothing and ask what it
should be — below 1.0.0 while nothing depends on this, 1.0.0 only if a compatibility promise is being
made from the start.

**A release already cut and not yet tagged.** Where the mainline takes changes only through a request,
the release commit lands after this command last ran (step 7). Look for it first:

```
git log --format='%h %s' --grep='^chore(release): ' <last tag>..HEAD
```

With no tag yet, search `HEAD` alone. Read the tag name from the subject with any trailing request
suffix stripped — a squash merge often lands it as `chore(release): v0.7.0 (#34)`, whose tag is
`v0.7.0`. A match whose tag does not exist is that release, landed and
waiting: offer to tag it (step 7, item 4) and propose nothing new until it is tagged.

The range itself, with bodies, because a break may be stated only in a footer (step 4):

```
git log --no-merges --format='%h %s%n%b%n--' <tag>..HEAD
git log --no-merges -E --grep='^BREAKING[ -]CHANGE:' --format='%h %s' <tag>..HEAD
```

The second is the cross-check: every commit it lists is a break, whatever its subject says. Merge
commits are left out because `git-commit-message` rule 9 exempts the ones git writes. An empty range →
nothing to release; say so and stop.

## 4. Classify every commit

By `git-commit-message`'s type table: `feat` → minor, `fix` → patch, a `!` or a `BREAKING CHANGE:`
footer → the break position, any other type → none. **Read the footer, not only the subject** — a break
stated only in the body is still a break, and it is the one classification that must not be missed.

**A commit you cannot classify** — not in Conventional Commits form, or a type the repository has not
mapped — is listed as unclassified with its subject. Never guess its weight: an under-counted break
ships as a compatible release and breaks everyone who upgrades. While any remain, the proposal is not
complete, so ask the person to classify each one before going on.

## 5. Attribute to members, where there are several

A repository whose members version independently has one version field per member — a manifest in
each member's directory: `pyproject.toml`, `package.json`, `Cargo.toml`, a plugin manifest. Attribute
each commit to every member whose directory it touches. A commit touching no member — documentation at
the root, CI, tooling — moves no number. A repository with one version is the case with one member.
Show the attribution in the proposal, so the person can correct it.

**A version derived from tags** — a build that reads the number from the VCS rather than from a field —
has no field to edit. The release is then the tag alone; say so, and skip the edit in step 7. Where
step 7 writes a note, it is that release's commit, `chore(release): <tag>` holding only the note, and
the tag goes on it.

## 6. Propose, then stop

Per member: the strongest classification among its commits, applied **once** to its current number.
Three `feat` commits are one minor bump, not three.

**Below 1.0.0, a break bumps the minor, never the major.** Reaching 1.0.0 is the act of making a
compatibility promise, and no commit type can make that decision for anyone — so this command never
proposes 1.0.0 on its own. A `feat` bumps the minor and a `fix` the patch. Say which of these applied.

**An aggregate version** — a meta-package, a bundle, anything whose number follows what it contains —
moves whenever a member does, because a repository's tag usually names it and a tag is never reused, and
by the strongest change that reaches its own users, read at its own number. Where they install the
members, from a bundle or a meta-package, every member's change reaches them. Where one artifact hides
the members, as an image does, commit types do not say what reaches them: propose the strongest, name
the commit that decides it, and ask whether the users can see it; a change only the other members see is
a patch.

```
Last release:  <tag>   <N> commits since, <M> unclassified

<member>       <current> -> <next>    <why, e.g. feat: <sha> <subject>>
<member>       <current>              unchanged
<aggregate>    <current> -> <next>    follows <member>'s minor

Tag:           <next tag, or one per member under per-member tags>
```

Under each bump, list the commits that justify it and nothing else. **Then ask for confirmation.**
Accept a different version if the person gives one — they may know of a break the types do not show,
which is the case the types exist to prevent and cannot always catch.

## 7. Cut it — only after an explicit yes

1. **Where the repository keeps its release notes in a file of its own** — a changelog it writes by
   hand, not a release tool's input and not only the forge's release pages — run `/release-notes` for
   the version just confirmed and go straight on: the version was the question, and the note is not
   held for a second one. An open question the note leaves is the exception: it is answered before
   the release commit. The note goes into the release commit, so the tag carries the note that
   describes it, and item 5 shows it. Until the release commit is on the shared branch it is cut
   from, or its tag is pushed, a note found wrong is corrected by amending that commit, and creating
   the tag again where there is one; after that, by a new commit (`git-branching` rule 5). Where the
   repository's own rules ask for the note to be read before the release, show it and wait. Where a
   tool owns the notes, they live only on the forge, or the repository keeps none, this item adds
   nothing.
2. Edit exactly the version fields the proposal named. Where the ecosystem's lockfile also records the
   project's own version — `package-lock.json`, `Cargo.lock`, `uv.lock` — regenerate it with the
   ecosystem's own lock command, or update that one entry, in the same commit: a lockfile left at the
   old number fails the next locked install or check. Nothing else goes into this commit but the note
   item 1 wrote.
3. Commit it as `chore(release): <tag>`. `chore`, because a release commit records no change of its own
   and must not propose another version — it is the one commit `git-commit-message` rule 2 lets touch
   the version. **Where the mainline takes changes only through a request**, the release commit is no
   exception: commit it on a branch, open the request, and tag in item 4 only once it has landed — on
   the release commit under a keep-every-commit merge method, on the squashed commit under squash.
   Running this command again after it lands finds that commit and offers the tag (step 3).
4. Tag that commit, annotated, spelled as step 3 settled — once per member under per-member tags. Pass
   the annotation on standard input, so no editor opens; it names the version and each member's bump:

```
git tag -a -F - <tag> <release commit> <<'EOF'
<tag>

<member> <current> -> <next>
EOF
```

5. Show `git show --stat HEAD`, the tag, and the note item 1 committed. **Do not push** unless the
   person asked for the push in so many words: once the tag leaves this machine it cannot be taken
   back.

## What this does not do

**Write the release note itself.** A consumer reads one to decide whether to upgrade, and a commit log
does not answer that question, so a note generated from these subjects is the wrong document with the
right name. The tag annotation is not a release note; `/release-notes` drafts one from the changes
themselves, and step 7 puts it in the release commit.

**Publish.** Building an artifact and uploading it to an index is the repository's pipeline, usually
run by CI on the pushed tag.

**Decide what a version promises.** What counts as breaking for a Python distribution, and when one
should reach 1.0.0, are `python-versioning`'s, in the `pyhouse-universal` plugin; this command reads the
types it is given and trusts them.
