#!/usr/bin/env python3
"""The workspace's commands, over parts.toml, the backlog, the epics and the decision records.

    scripts/workspace.py clone  [part ...]    clone the parts that live in repositories of their own into repos/
    scripts/workspace.py pull   [part ...]    fetch, and fast-forward a clean checkout of the default branch
    scripts/workspace.py status [part ...]    branch, distance from origin, local changes and worktrees
    scripts/workspace.py worktree <branch> [part]
                                              a worktree in worktrees/; without a part, or for a part that lives
                                              in this repository, a worktree of this repository
    scripts/workspace.py worktree-remove <branch> [part] [--drop-ignored]
                                              remove it; refused while it holds uncommitted work, or files git
                                              ignores, unless --drop-ignored says those may go
    scripts/workspace.py index                write the generated indexes: backlog/README.md, docs/adr/README.md
    scripts/workspace.py check                parts.toml, the clones, links, tasks, epics, decision records, indexes

Needs git and Python 3.11 or later, nothing else.
"""

import argparse
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:
    sys.exit("workspace.py needs Python 3.11 or later")

HERE = Path(__file__).resolve().parent.parent  # the tree this script lies in, possibly a worktree


def git(where: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", "-C", str(where), *args], capture_output=True, text=True, check=False)


def main_checkout() -> Path:
    """The repository's main checkout: the clones and the worktrees lie under it, whichever tree runs this."""
    first = git(HERE, "worktree", "list", "--porcelain").stdout.partition("\n")[0]
    return Path(first.removeprefix("worktree ")) if first.startswith("worktree ") else HERE


MAIN = main_checkout()
BACKLOG = HERE / "backlog"
EPICS = HERE / "active-work"
RECORDS = HERE / "docs" / "adr"

# ── parts.toml ───────────────────────────────────────────────────────────────────────────────────────────────────────

MANIFEST = HERE / "parts.toml"
SECTIONS = {"root", "defaults", "parts"}
ROOT_FIELDS = {"name", "default_branch", "records_from"}
NAME = re.compile(r"[A-Za-z0-9][\w.-]*")
BRANCH = re.compile(r"[^\s<>~^:?*\[\\]+")
DEFAULT_FIELDS = {"remote_base"}
PART_FIELDS = {
    "path": str, "url": str, "default_branch": str, "role": str, "lands": str,
    "commands": dict, "deploy": str, "docs": list, "notes": str,
}
COMMANDS = {"setup", "check", "test", "run", "other"}


@dataclass(frozen=True)
class Repo:
    """A git repository of the system: this one, or one a part lives in."""

    name: str
    path: Path
    default_branch: str
    url: str | None = None


@dataclass
class Manifest:
    root: Repo
    outside: dict[str, Repo] = field(default_factory=dict)
    inside: dict[str, str] = field(default_factory=dict)
    docs: dict[str, list[str]] = field(default_factory=dict)
    records_from: str = "0000"
    problems: list[str] = field(default_factory=list)

    @property
    def names(self) -> set[str]:
        return {self.root.name, *self.outside, *self.inside}

    def repo_of(self, part: str | None) -> Repo:
        if part is None or part == self.root.name or part in self.inside:
            return self.root
        if part not in self.outside:
            sys.exit(f"{part} is not in parts.toml")
        return self.outside[part]


def read_manifest() -> Manifest:
    manifest = Manifest(Repo(MAIN.name, MAIN, "main"))
    try:
        data = tomllib.loads(MANIFEST.read_text())
    except (OSError, tomllib.TOMLDecodeError) as error:
        manifest.problems.append(f"parts.toml: {error}")
        return manifest
    say = manifest.problems.append
    for section in sorted(data.keys() - SECTIONS):
        say(f"parts.toml: [{section}] is not a section of it")
    root, defaults, parts = (data.get(name, {}) for name in ("root", "defaults", "parts"))
    if not all(isinstance(table, dict) for table in (root, defaults, parts)):
        say("parts.toml: root, defaults and parts are tables")
        return manifest
    for title, table, known in (("root", root, ROOT_FIELDS), ("defaults", defaults, DEFAULT_FIELDS)):
        for name in sorted(table.keys() - known):
            say(f"parts.toml: [{title}] has {name}, not a field of it")
        for name, value in table.items():
            if name in known and not (isinstance(value, str) and value):
                say(f"parts.toml: [{title}] {name} is a non-empty string")
                return manifest
    for name in ("name", "default_branch"):
        if name not in root:
            say(f"parts.toml: [root] lacks {name}")
    if not NAME.fullmatch(root.get("name", MAIN.name)):
        say(f"parts.toml: [root] name is letters, digits, `.`, `_` and `-`, not {root['name']!r}")
    if not BRANCH.fullmatch(root.get("default_branch", "main")):
        say(f"parts.toml: [root] default_branch is a branch, not {root['default_branch']!r}")
    if not re.fullmatch(r"\d{4}", root.get("records_from", "0000")):
        say("parts.toml: [root] records_from is a record's number, four digits")
    manifest.records_from = root.get("records_from", "0000")
    manifest.root = Repo(root.get("name", MAIN.name), MAIN, root.get("default_branch", "main"))
    for name, fields in parts.items():
        found = part_problems(name, fields, defaults, manifest.root.name)
        manifest.problems += [f"parts.toml: {name} {problem}" for problem in found]
        if found:
            continue
        manifest.docs[name] = fields.get("docs", [])
        if "path" in fields:
            path = os.path.normpath(fields["path"])
            if path in manifest.inside.values():
                say(f"parts.toml: {name} has the path of another part")
            manifest.inside[name] = path
        else:
            url = fields.get("url") or f"{defaults['remote_base']}/{name}.git"
            manifest.outside[name] = Repo(name, MAIN / "repos" / name, fields["default_branch"], url)
    return manifest


def part_problems(name: str, fields: object, defaults: dict[str, str], root: str) -> list[str]:
    if not isinstance(fields, dict):
        return ["is not a table"]
    found = [f"has {key}, not a field of a part" for key in fields if key not in PART_FIELDS]
    for key, kind in PART_FIELDS.items():
        if key in fields and (not isinstance(fields[key], kind) or not fields[key]):
            found.append(f"{key} is a non-empty {'string' if kind is str else 'table' if kind is dict else 'list'}")
    if "role" not in fields:
        found.append("lacks role")
    if name == root:
        found.append("has this repository's own name")
    if not BRANCH.fullmatch(str(fields.get("default_branch", "main"))):
        found.append(f"default_branch is a branch, not {fields['default_branch']!r}")
    docs = fields.get("docs")
    if isinstance(docs, list) and not all(isinstance(doc, str) for doc in docs):
        found.append("docs is a list of paths")
    if not NAME.fullmatch(name):
        found.append("is not a name of letters, digits, `.`, `_` and `-`")
    if "path" in fields:
        inside = (HERE / str(fields["path"])).resolve()
        if inside == HERE or not inside.is_relative_to(HERE):
            found.append("path is not a folder inside this repository")
        found += [f"lives in this repository (path), so {key} does not apply" for key in ("url", "default_branch")
                  if key in fields]
    else:
        if "default_branch" not in fields:
            found.append("lacks default_branch (or path, where it lives in this repository)")
        if "url" not in fields and "remote_base" not in defaults:
            found.append("lacks url, and [defaults] has no remote_base")
    commands = fields.get("commands")
    if isinstance(commands, dict):
        other = commands.get("other", {})
        values = [value for key, value in commands.items() if key != "other"]
        if not isinstance(other, dict) or not all(isinstance(value, str) for value in [*values, *other.values()]):
            found.append("commands are strings, and other is a table of them")
        found += [f"commands has {key}, expected {', '.join(sorted(COMMANDS))}" for key in commands
                  if key not in COMMANDS]
    return found


def usable_manifest() -> Manifest:
    manifest = read_manifest()
    if manifest.problems:
        sys.exit("\n".join(f"! {problem}" for problem in manifest.problems))
    return manifest


# ── the repositories ─────────────────────────────────────────────────────────────────────────────────────────────────


def is_clone(path: Path) -> bool:
    return (path / ".git").exists()


def has_origin(repo: Repo) -> bool:
    return "origin" in git(repo.path, "remote").stdout.split()


def has_ref(repo: Repo, ref: str) -> bool:
    return git(repo.path, "rev-parse", "--verify", "--quiet", ref).returncode == 0


def why(result: subprocess.CompletedProcess[str]) -> str:
    return " ".join(result.stderr.split()) or f"git exited {result.returncode}"


def chosen(manifest: Manifest, parts: list[str]) -> list[Repo]:
    repos = [manifest.repo_of(part) for part in parts] or [manifest.root, *manifest.outside.values()]
    return list(dict.fromkeys(repos))


def clone(manifest: Manifest, parts: list[str]) -> int:
    failed = 0
    for repo in chosen(manifest, parts):
        if repo.url is None:
            continue
        if is_clone(repo.path):
            print(f"{repo.name}: already in {repo.path}")
            continue
        repo.path.parent.mkdir(parents=True, exist_ok=True)
        print(f"{repo.name}: cloning {repo.url}", flush=True)
        failed += subprocess.run(["git", "clone", "--branch", repo.default_branch, repo.url, str(repo.path)],
                                 check=False).returncode != 0
    return 1 if failed else 0


def pull(manifest: Manifest, parts: list[str]) -> int:
    failed = 0
    for repo in chosen(manifest, parts):
        if not is_clone(repo.path):
            print(f"! {repo.name}: not cloned")
            continue
        fetched = git(repo.path, "fetch", "--prune", "origin")
        if fetched.returncode:
            print(f"! {repo.name}: fetch failed: {why(fetched)}")
            failed += 1
            continue
        branch = git(repo.path, "branch", "--show-current").stdout.strip()
        if branch != repo.default_branch:
            print(f"! {repo.name}: on {branch or 'a detached commit'}, fetched only")
        elif git(repo.path, "status", "--porcelain", "--untracked-files=no").stdout:
            print(f"! {repo.name}: has uncommitted changes, fetched only")
        else:
            merged = git(repo.path, "merge", "--ff-only", f"origin/{branch}")
            print(f"! {repo.name}: {why(merged)}" if merged.returncode else f"{repo.name}: {branch} is current")
            failed += merged.returncode != 0
    return 1 if failed else 0


def status(manifest: Manifest, parts: list[str]) -> int:
    rows = [("repository", "branch", "origin", "changes", "worktrees")]
    for repo in chosen(manifest, parts):
        if not is_clone(repo.path):
            rows.append((repo.name, "not cloned", "", "", ""))
            continue
        distance = git(repo.path, "rev-list", "--left-right", "--count", "HEAD...@{upstream}")
        rows.append((
            repo.name,
            git(repo.path, "branch", "--show-current").stdout.strip() or "detached",
            "no upstream" if distance.returncode else "+{} -{}".format(*distance.stdout.split()),
            str(len(git(repo.path, "status", "--porcelain").stdout.splitlines())),
            str(git(repo.path, "worktree", "list").stdout.count("\n") - 1),
        ))
    widths = [max(map(len, column)) for column in zip(*rows, strict=True)]
    for row in rows:
        print("  ".join(cell.ljust(width) for cell, width in zip(row, widths, strict=True)).rstrip())
    return 0


# ── worktrees ────────────────────────────────────────────────────────────────────────────────────────────────────────

def worktree_path(repo: Repo, branch: str) -> Path:
    return MAIN / "worktrees" / f"{repo.name}-{branch.replace('/', '-')}"


# Folders every tool of their kind makes again: naming them each time would teach the reader to skip the list.
MADE_AGAIN = {"node_modules", "__pycache__", ".venv"}


def is_dotenv(name: str) -> bool:
    base = Path(name).name
    return base.startswith(".env") or base.endswith(".env")


def is_cache(folder: Path) -> bool:
    return folder.name in MADE_AGAIN or (folder / "CACHEDIR.TAG").is_file()


def branch_in(tree: Path) -> str:
    return git(tree, "branch", "--show-current").stdout.strip()


def worktree(manifest: Manifest, branch: str, part: str | None) -> int:
    repo = manifest.repo_of(part)
    if not is_clone(repo.path):
        sys.exit(f"{repo.name} is not cloned: scripts/workspace.py clone {repo.name}")
    target = worktree_path(repo, branch)
    if target.exists():
        sys.exit(f"{target} already exists, on {branch_in(target) or 'no branch'}")
    if has_origin(repo):
        fetched = git(repo.path, "fetch", "origin")
        if fetched.returncode:
            print(f"! fetch failed, going on from the last one: {why(fetched)}")
    base, remote_base = repo.default_branch, f"origin/{repo.default_branch}"
    if has_ref(repo, f"refs/heads/{branch}"):
        args = [str(target), branch]
    elif has_ref(repo, f"refs/remotes/origin/{branch}"):
        args = ["--track", "-b", branch, str(target), f"origin/{branch}"]
    else:
        start = remote_base if has_ref(repo, f"refs/remotes/{remote_base}") else base
        if not has_ref(repo, start):
            sys.exit(f"{repo.name} has no commit on {base}: commit there first, or correct default_branch in parts.toml")
        args = ["--no-track", "-b", branch, str(target), start]
        ahead = git(repo.path, "rev-list", "--count", f"{start}..refs/heads/{base}").stdout.strip()
        if ahead not in ("", "0"):
            print(f"! the local {base} has {ahead} commit(s) that {start} lacks; {branch} starts without them")
    added = git(repo.path, "worktree", "add", *args)
    if added.returncode:
        sys.exit(why(added))
    print(target / manifest.inside.get(part or "", ""))
    print("It has none of the files git ignores, env files among them: copy in the ones the work needs.")
    return 0


def worktree_remove(manifest: Manifest, branch: str, part: str | None, drop_ignored: bool) -> int:
    repo = manifest.repo_of(part)
    target = worktree_path(repo, branch)
    if not is_clone(target):
        sys.exit(f"{target} is not a worktree")
    if branch_in(target) != branch:  # two branches can give one folder name: a/b-c and a-b/c
        sys.exit(f"{target} is on {branch_in(target) or 'no branch'}, not on {branch}: left as it is")
    uncommitted = git(target, "status", "--short").stdout
    if uncommitted:
        print(f"{target} holds uncommitted work:\n{uncommitted}Commit it, or remove it yourself.")
    listed = git(target, "ls-files", "-z", "--others", "--ignored", "--exclude-standard", "--directory").stdout
    ignored = [name for name in listed.split("\0") if name and not is_cache(target / name)]
    if ignored and not drop_ignored:
        dotenv = [name for name in ignored if is_dotenv(name)]
        for title, names in (
            ("It holds env files, which would go with it:", dotenv),
            ("It holds files git ignores, which would go with it:", [name for name in ignored if name not in dotenv]),
        ):
            if names:
                print(title)
                print("\n".join(f"  {name}" for name in names))
        print("Copy what is worth keeping to the main checkout, env files inside a listed folder too; "
              "then run this again with --drop-ignored.")
    if uncommitted or (ignored and not drop_ignored):
        return 1
    # Never --force: git's own refusal is the last guard of uncommitted work.
    removed = git(repo.path, "worktree", "remove", str(target))
    if removed.returncode:
        sys.exit(why(removed))
    print(f"removed {target}; the branch {branch} is kept")
    return 0


# ── markdown with a fixed form ───────────────────────────────────────────────────────────────────────────────────────

FENCE = re.compile(r"^```.*?^```[^\n]*$", re.MULTILINE | re.DOTALL)
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`)(?:(?!\n\s*\n).)+?(?<!`)\1(?!`)", re.DOTALL)
LINK = re.compile(r"""\[([^\]]*)\]\((<[^>]+>|[^)\s]+)(?:\s+["'][^)]*)?\)""")
HEADER_FIELD = re.compile(r"^- ([A-Z][a-z]+(?: [a-z]+)*):\s*(.*)$")
DAY = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")


def title_of(text: str) -> str:
    first = text.partition("\n")[0]
    return first[2:].strip() if first.startswith("# ") else ""


def sections_of(text: str) -> dict[str, str]:
    parts = re.split(r"^## (.+)$", FENCE.sub("(code)", text), flags=re.MULTILINE)
    return {name.strip(): body.strip() for name, body in zip(parts[1::2], parts[2::2], strict=True)}


def is_day(text: str) -> bool:
    try:
        date.fromisoformat(text)
    except ValueError:
        return False
    return bool(DAY.fullmatch(text))


def shown(path: Path) -> str:
    return path.relative_to(HERE).as_posix()


def link_problems() -> list[str]:
    own = ("docs/", "active-work/", "backlog/", "workflows/", "conventions/")
    listed = git(HERE, "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "*.md").stdout
    found = []
    for name in listed.split("\0"):
        page = HERE / name
        if not name or not page.is_file() or ("/" in name and not name.startswith(own)):
            continue
        for _, target in LINK.findall(INLINE_CODE.sub("", FENCE.sub("", page.read_text(errors="replace")))):
            path = target.strip("<>").partition("#")[0]
            # a scheme or a site's root: nothing on this disk answers for it
            if path and not re.match(r"[a-z]+:|/", path) and not link_holds(page.parent / path):
                found.append(f"{name}: broken link {target}")
    return found


def link_holds(target: Path) -> bool:
    """Whether a link's target exists; one into a clone is looked up in the main checkout's, where it is cloned."""
    place = Path(os.path.normpath(target))
    if place.is_relative_to(HERE / "repos"):
        place = MAIN / place.relative_to(HERE)
        parts = place.relative_to(MAIN / "repos").parts
        return not parts or not is_clone(MAIN / "repos" / parts[0]) or place.exists()
    return place.exists()


# ── the backlog ──────────────────────────────────────────────────────────────────────────────────────────────────────

TASK_REQUIRED = ("Kind", "Who", "Since")
TASK_FIELDS = {*TASK_REQUIRED, "Parts", "Where", "Source", "Waits on"}


@dataclass(frozen=True)
class Task:
    path: Path
    title: str
    fields: dict[str, str]

    @property
    def parts(self) -> list[str]:
        return [name.strip() for name in self.fields.get("Parts", "").split(",") if name.strip()]

    @property
    def waits_on(self) -> list[tuple[str, Path]]:
        links = LINK.findall(self.fields.get("Waits on", ""))
        return [(label, (self.path.parent / target.partition("#")[0]).resolve()) for label, target in links]


def read_task(path: Path) -> Task:
    text = path.read_text()
    fields: dict[str, str] = {}
    last = ""
    for line in text.splitlines()[1:]:
        match = HEADER_FIELD.match(line)
        if match:
            last = match.group(1)
            fields[last] = match.group(2).strip()
        elif last and line.startswith("  "):
            fields[last] += " " + line.strip()
        elif line.strip() or fields:
            break
    return Task(path, title_of(text), fields)


def backlog_tasks() -> list[Task]:
    return [read_task(path) for path in sorted(BACKLOG.rglob("*.md")) if path.name != "README.md"]


def all_tasks() -> list[Task]:
    return backlog_tasks() + [read_task(path) for path in sorted(EPICS.glob("*/tasks/*.md"))]


def unknown_task_fields() -> list[str]:
    """Fields this script does not read: a project's own, or a misspelt one, so they are named and not refused."""
    return [f"{shown(task.path)}: {name}" for task in all_tasks() for name in task.fields if name not in TASK_FIELDS]


def task_problems(manifest: Manifest) -> list[str]:
    found = []
    for task in all_tasks():
        problems = [] if task.title else ["no `# title` on its first line"]
        problems += [f"lacks {name}" for name in TASK_REQUIRED if not task.fields.get(name)]
        if task.fields.get("Since") and not is_day(task.fields["Since"][:10]):
            problems.append("Since begins with a date, YYYY-MM-DD")
        problems += [f"Parts names {name}, not in parts.toml" for name in task.parts if name not in manifest.names]
        if "Waits on" in task.fields and not task.waits_on:
            problems.append("Waits on links the tasks it names")
        problems += [f"waits on {label}, no such task" for label, path in task.waits_on if not path.is_file()]
        found += [f"{shown(task.path)}: {problem}" for problem in problems]
    return found


def backlog_index() -> str:
    tasks = backlog_tasks()
    out = ["# Backlog", "", "Generated by `scripts/workspace.py index` from each task's header; do not edit it. What a task holds and how",
           "one is taken: [workflows/tasks](../workflows/tasks.md)."]
    for part in sorted({task.parts[0] if task.parts else "" for task in tasks}):
        out += ["", f"## {part or 'No part'}", "", "| Task | Kind | Who | Parts | Waits on |", "| --- | --- | --- | --- | --- |"]
        for task in tasks:
            if (task.parts[0] if task.parts else "") != part:
                continue
            waits = ", ".join(label for label, _ in task.waits_on)
            cells = (f"[{task.title}]({task.path.relative_to(BACKLOG).as_posix()})", task.fields.get("Kind", ""),
                     task.fields.get("Who", ""), ", ".join(task.parts), waits)
            out.append(f"| {' | '.join(cell.replace('|', '/') for cell in cells)} |")
    if not tasks:
        out += ["", "Nothing."]
    return "\n".join(out) + "\n"


# ── epics ────────────────────────────────────────────────────────────────────────────────────────────────────────────

EPIC_SECTIONS = ("Overview", "State", "Next steps")


def epic_problems() -> list[str]:
    found = []
    for epic in sorted(path for path in EPICS.iterdir() if path.is_dir()) if EPICS.is_dir() else []:
        page = epic / "README.md"
        if not (epic / "log.md").is_file():
            found.append(f"{shown(epic)}: no log.md")
        if not page.is_file():
            found.append(f"{shown(epic)}: no README.md")
            continue
        text = page.read_text()
        sections = sections_of(text)
        found += [f"{shown(page)}: no `## {name}`, or nothing in it" for name in EPIC_SECTIONS if not sections.get(name)]
        if sections.get("State") and not DAY.search(sections["State"]):
            found.append(f"{shown(page)}: State has no date")
        found += [f"{shown(page)}: tasks/{task.name} is not named in it" for task in sorted(epic.glob("tasks/*.md"))
                  if f"tasks/{task.name}" not in text]
    return found


# ── decision records ─────────────────────────────────────────────────────────────────────────────────────────────────

RECORD_NAME = re.compile(r"^(\d{4})-[a-z0-9-]+\.md$")
RECORD_SECTIONS = ("Context", "Options considered", "Decision", "Consequences")
# up to a blank line, a heading or another `Name:` line
STATUS = re.compile(r"^Status:\s*(.+?)\.?\s*(?=\n\s*\n|\n#|\n[A-Z][\w -]*:|\Z)", re.MULTILINE | re.DOTALL)
STATUS_FORM = re.compile(r"^(proposed, \d{4}-\d{2}-\d{2}|(accepted|rejected), \d{4}-\d{2}-\d{2}, by \S|superseded by ADR-\d{4})")


def records() -> list[Path]:
    return [path for path in sorted(RECORDS.glob("*.md")) if path.name != "README.md"]


def status_of(text: str) -> str:
    match = STATUS.search(FENCE.sub("", text))
    return " ".join(match.group(1).split()) if match else ""


def record_problems(manifest: Manifest) -> list[str]:
    found = []
    seen: dict[str, str] = {}
    texts = {path.name[:4]: path.read_text() for path in records()}
    for path in records():
        text, name = path.read_text(), RECORD_NAME.match(path.name)
        problems = []
        if not name:
            found.append(f"{shown(path)}: a record is named NNNN-<decision>.md")
            continue
        number = name.group(1)
        if number in seen:
            problems.append(f"has the number of {seen[number]}")
        seen[number] = path.name
        if number < manifest.records_from:  # written before this form
            found += [f"{shown(path)}: {problem}" for problem in problems]
            continue
        if not title_of(text).startswith(f"ADR-{number}: "):
            problems.append(f"its first line is `# ADR-{number}: <the decision>`")
        state, sections = status_of(text), sections_of(text)
        if not STATUS_FORM.match(state) or not all(map(is_day, DAY.findall(state))):
            problems.append("its Status is `proposed, <date>`, `accepted, <date>, by <name>`, `rejected, <date>, by "
                            "<name>` or `superseded by ADR-NNNN`")
        problems += [f"no `## {section}`, or nothing in it" for section in RECORD_SECTIONS if not sections.get(section)]
        if "Open points" in sections and not state.startswith("proposed"):
            problems.append("has Open points, though it is no longer proposed")
        for verb, other in re.findall(r"(by|supersedes|amends) ADR-(\d{4})", state, re.IGNORECASE):
            if other not in texts or other == number:
                problems.append(f"its Status names ADR-{other}, not another record")
            elif (not state.startswith(("proposed", "rejected")) and other >= manifest.records_from
                  # a superseded record names only its successor, so one that amended it is no longer named there
                  and (verb.lower() == "supersedes" or not status_of(texts[other]).startswith("superseded"))
                  and f"ADR-{number}" not in status_of(texts[other])):
                problems.append(f"its Status names ADR-{other}, whose own does not name ADR-{number}")
        found += [f"{shown(path)}: {problem}" for problem in problems]
    return found


def records_index() -> str:
    out = ["# Decision records", "", "Generated by `scripts/workspace.py index` from each record; do not edit it. When a decision is recorded here and how",
           "one is written, accepted and changed: [workflows/decisions](../../workflows/decisions.md).", ""]
    rows = []
    for path in records():
        text = path.read_text()
        title = re.sub(r"^ADR-[0-9]+: ", "", title_of(text))
        # a record older than this form may keep its status under a heading
        status = status_of(text) or next(iter(sections_of(text).get("Status", "").strip().splitlines()), "")
        rows.append(f"| [{path.name[:4]}]({path.name}) | {title} | {status} |")
    return "\n".join(out + (["| ADR | Decision | Status |", "| --- | --- | --- |", *rows] if rows else ["None yet."])) + "\n"


# ── index and check ──────────────────────────────────────────────────────────────────────────────────────────────────


GENERATED = "Generated by `scripts/workspace.py index`"


def indexes() -> dict[Path, str]:
    made = {BACKLOG: backlog_index, RECORDS: records_index}
    return {folder / "README.md": make() for folder, make in made.items() if folder.is_dir()}


def write_indexes() -> int:
    kept = 0
    for path, text in indexes().items():
        if path.is_file() and GENERATED not in path.read_text():
            print(f"! {shown(path)} was written by hand: move what it says elsewhere and delete it, then run this again")
            kept += 1
            continue
        path.write_text(text)
        print(f"wrote {shown(path)}")
    return 1 if kept else 0


def same_remote(one: str, other: str) -> bool:
    def bare(url: str) -> str:
        host_and_path = re.sub(r"^(\w+://)?([^@/]+@)?", "", url)
        return re.sub(r":(\d+/)?", "/", host_and_path, count=1).removesuffix("/").removesuffix(".git")
    return bare(one) == bare(other)


def part_checks(manifest: Manifest) -> tuple[list[str], list[str]]:
    """What is wrong with the parts on disk, and the parts nothing was checked for."""
    found, unchecked = [], []
    places = {name: HERE / path for name, path in manifest.inside.items()}
    found += [f"parts.toml: {name} path {manifest.inside[name]} is not a folder" for name, place in places.items()
              if not place.is_dir()]
    for name, repo in manifest.outside.items():
        if not is_clone(repo.path):
            unchecked.append(name)
            continue
        places[name] = repo.path
        origin = git(repo.path, "remote", "get-url", "origin").stdout.strip()
        if not same_remote(origin, repo.url or ""):
            found.append(f"{name}: its origin is {origin}, parts.toml says {repo.url}")
        if not has_ref(repo, f"refs/remotes/origin/{repo.default_branch}"):
            found.append(f"{name}: origin has no {repo.default_branch}, as of the last fetch")
    found += [f"{name}: docs names {doc}, which does not exist" for name, place in places.items() if place.is_dir()
              for doc in manifest.docs[name] if not (place / doc).exists()]
    clones = MAIN / "repos"
    found += [f"repos/{path.name} is not in parts.toml" for path in sorted(clones.iterdir() if clones.is_dir() else [])
              if is_clone(path) and path.name not in manifest.outside]
    return found, unchecked


def check(manifest: Manifest) -> int:
    on_disk, unchecked = part_checks(manifest)
    found = manifest.problems + on_disk + link_problems() + task_problems(manifest) + epic_problems() + record_problems(manifest)
    found += [f"{shown(path)} is stale: run scripts/workspace.py index" for path, text in indexes().items()
              if not path.is_file() or path.read_text() != text]
    for problem in found:
        print(f"! {problem}")
    for field in unknown_task_fields():
        print(f"? {field} is a field this script does not read")
    if unchecked:
        print(f"not checked, not cloned: {', '.join(unchecked)}")
    print(f"check: {len(found)} problem(s)" if found else "check: ok" + (" for the rest" if unchecked else ""))
    return 1 if found else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("clone", "pull", "status"):
        commands.add_parser(name).add_argument("parts", nargs="*")
    for name in ("worktree", "worktree-remove"):
        command = commands.add_parser(name)
        command.add_argument("branch")
        command.add_argument("part", nargs="?")
        if name == "worktree-remove":
            command.add_argument("--drop-ignored", action="store_true")
    commands.add_parser("index")
    commands.add_parser("check")
    args = parser.parse_args()
    if args.command == "check":
        return check(read_manifest())
    if args.command == "index":
        return write_indexes()
    manifest = usable_manifest()
    if args.command == "worktree":
        return worktree(manifest, args.branch, args.part)
    if args.command == "worktree-remove":
        return worktree_remove(manifest, args.branch, args.part, args.drop_ignored)
    return {"clone": clone, "pull": pull, "status": status}[args.command](manifest, args.parts)


if __name__ == "__main__":
    sys.exit(main())
