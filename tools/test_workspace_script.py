"""Cases for the script pyhouse-meta lays into a repository (`plugins/pyhouse-meta/base/scripts/workspace.py`).

Run from the repository root: `python3 tools/test_workspace_script.py`, or its two classes at once, `… Check` and
`… Repositories`, which share nothing. Standard library only. Each test lays the script into a small system of its
own: a root repository with one part inside it and one in a repository of its own, both with a bare repository as
origin.
"""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "plugins" / "pyhouse-meta" / "base"
ENV = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_AUTHOR_NAME": "a", "GIT_AUTHOR_EMAIL": "a@a",
       "GIT_COMMITTER_NAME": "a", "GIT_COMMITTER_EMAIL": "a@a"}
TASK = "# Do it\n\n- Kind: fix\n- Who: anyone\n- Since: 2026-01-02\n- Source: review\n- Parts: api\n\nWhy.\n"
EPIC = "# It works\n\n## Overview\n\nGoal.\n\n## State\n\n2026-01-02: begun.\n\n## Next steps\n\n1. Go on.\n"
RECORD = ("# ADR-0001: One queue\n\nStatus: accepted, 2026-01-02, by Ann.\n\n## Context\n\nA.\n\n## Options considered\n\nB.\n\n"
          "## Decision\n\nC.\n\n## Consequences\n\nD.\n")


def run(*args: str, cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, cwd=cwd, env=ENV, capture_output=True, text=True, check=False)


class System(unittest.TestCase):
    """The system each test runs in; holds no test itself."""

    def setUp(self) -> None:
        self.dir = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.dir)
        self.root = self.repository("system", {
            "parts.toml": f"""[root]
name = "system"
default_branch = "main"

[defaults]
remote_base = "{self.dir}/origins"

[parts.api]
path = "services/api"
role = "Answers requests"

[parts.infra]
default_branch = "main"
role = "Runs it"
lands = "the platform team"
docs = ["README.md"]
""",
            "services/api/main.txt": "code\n",
            ".gitignore": (BASE / "gitignore").read_text(),
        })
        self.repository("infra", {"README.md": "# Infra\n", ".gitignore": ".env\nsecrets/\nnode_modules/\ncache/\n"})
        for name in ("docs/system-map.md", "docs/contracts/README.md", "docs/environments/README.md",
                     "active-work/README.md", "workflows/epics.md", "workflows/tasks.md", "workflows/decisions.md", "workflows/changes.md",
                     "conventions/documentation.md", "conventions/agents.md", "scripts/workspace.py"):
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(BASE / name, self.root / name)
        for name in ("backlog", "docs/adr"):
            (self.root / name).mkdir()
        self.ok("index")
        self.commit(self.root)

    def repository(self, name: str, files: dict[str, str]) -> Path:
        origin, work = self.dir / "origins" / f"{name}.git", self.dir / name
        run("git", "init", "-q", "--bare", "-b", "main", str(origin), cwd=self.dir)
        run("git", "clone", "-q", str(origin), str(work), cwd=self.dir)
        run("git", "checkout", "-q", "-B", "main", cwd=work)
        for path, text in files.items():
            self.write(work / path, text)
        self.commit(work)
        return work

    def commit(self, work: Path) -> None:
        run("git", "add", "-A", cwd=work)
        run("git", "commit", "-qm", "chore: x", cwd=work)
        pushed = run("git", "push", "-q", "-u", "origin", "main", cwd=work)
        self.assertEqual(pushed.returncode, 0, pushed.stderr)

    def write(self, path: Path, text: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def script(self, *args: str, tree: Path | None = None) -> tuple[int, str]:
        tree = tree or self.root
        done = run(sys.executable, "scripts/workspace.py", *args, cwd=tree)
        self.assertNotIn("Traceback", done.stderr)
        return done.returncode, done.stdout + done.stderr

    def ok(self, *args: str, tree: Path | None = None) -> str:
        code, out = self.script(*args, tree=tree)
        self.assertEqual(code, 0, out)
        return out

    def refused(self, *args: str, says: str, tree: Path | None = None) -> None:
        code, out = self.script(*args, tree=tree)
        self.assertNotEqual(code, 0, out)
        self.assertIn(says, out)

    def edit_manifest(self, old: str, new: str) -> None:
        path = self.root / "parts.toml"
        self.assertIn(old, path.read_text())
        path.write_text(path.read_text().replace(old, new))


class Check(System):
    def test_the_base_as_laid_passes_and_says_what_it_did_not_check(self) -> None:
        self.assertIn("not checked, not cloned: infra", self.ok("check"))
        self.ok("clone")
        self.assertNotIn("not checked", self.ok("check"))

    def test_a_worktree_of_the_root_checks_the_main_checkouts_clones(self) -> None:
        self.ok("clone")
        self.ok("worktree", "feat/x")
        self.assertNotIn("not checked", self.ok("check", tree=self.root / "worktrees" / "system-feat-x"))

    def test_manifest_mistakes_are_named(self) -> None:
        for old, new, says in (
            ('role = "Runs it"', 'rolle = "Runs it"', "infra has rolle"),
            ('default_branch = "main"\nrole', "role", "infra lacks default_branch"),
            ('role = "Answers requests"', 'role = ""', "api role is a non-empty string"),
            ('path = "services/api"', 'path = "services/gone"', "services/gone is not a folder"),
            ('docs = ["README.md"]', 'docs = "README.md"', "infra docs is a non-empty list"),
            ("[defaults]", "[default]", "[default] is not a section"),
            ("[root]", "[root", "parts.toml:"),
            ('name = "system"', 'name = "<this repository\'s name>"', "[root] name is letters"),
            ('default_branch = "main"\n\n', 'default_branch = "<the branch>"\n\n', "[root] default_branch is a branch"),
            ('path = "services/api"', 'path = "../infra"', "path is not a folder inside"),
            ('path = "services/api"', 'path = "."', "path is not a folder inside"),
            ("[parts.infra]", '[parts.web]\npath = "services/api/"\nrole = "x"\n\n[parts.infra]', "the path of another part"),
            ("[parts.infra]", '[parts.web]\npath = "./services//api"\nrole = "x"\n\n[parts.infra]', "the path of another part"),
            ('default_branch = "main"\nrole', 'default_branch = "<main>"\nrole', "infra default_branch is a branch"),
            ('role = "Answers requests"', 'role = "x"\ndocs = [1]', "docs is a list of paths"),
            ("[parts.infra]", "[parts.api.commands]\ntest = 5\n\n[parts.infra]", "commands are strings"),
            ("[parts.infra]", '[parts.api.commands]\nother = "make x"\n\n[parts.infra]', "commands are strings"),
        ):
            with self.subTest(new):
                before = (self.root / "parts.toml").read_text()
                self.edit_manifest(old, new)
                self.refused("check", says=says)
                (self.root / "parts.toml").write_text(before)

    def test_a_manifest_with_no_parts_passes(self) -> None:
        (self.root / "parts.toml").write_text('[root]\nname = "system"\ndefault_branch = "main"\n')
        self.ok("check")

    def test_a_repository_without_a_backlog_passes(self) -> None:
        shutil.rmtree(self.root / "backlog")
        self.ok("index")
        self.ok("check")

    def test_task_mistakes_are_named(self) -> None:
        for old, new, says in (
            ("- Kind: fix\n", "", "lacks Kind"),
            ("Since: 2026-01-02", "Since: soon", "Since begins with a date"),
            ("Parts: api", "Parts: web", "Parts names web"),
            ("- Who: anyone\n", "", "lacks Who"),
            ("Parts: api", "Parts: api\n- Waits on: b", "Waits on links the tasks"),
            ("Parts: api", "Parts: api\n- Waits on: [b](b.md)", "waits on b, no such task"),
        ):
            with self.subTest(new):
                self.write(self.root / "backlog/area/a.md", TASK.replace(old, new))
                self.ok("index")
                self.refused("check", says=says)

    def test_a_kind_and_a_field_of_the_projects_own_pass(self) -> None:
        self.write(self.root / "backlog/a.md", TASK.replace("Kind: fix", "Kind: research\n- Priority: high"))
        self.ok("index")
        self.assertIn("backlog/a.md: Priority is a field this script does not read", self.ok("check"))

    def test_a_stale_index_is_named(self) -> None:
        self.write(self.root / "backlog/a.md", TASK)
        self.refused("check", says="backlog/README.md is stale")
        self.ok("index")
        self.ok("check")

    def test_epic_mistakes_are_named(self) -> None:
        self.write(self.root / "active-work/e/README.md", EPIC)
        self.refused("check", says="no log.md")
        self.write(self.root / "active-work/e/log.md", "# Log\n")
        self.ok("check")
        self.write(self.root / "active-work/e/tasks/a.md", TASK)
        self.refused("check", says="tasks/a.md is not named")
        self.write(self.root / "active-work/e/README.md", EPIC.replace("2026-01-02: ", ""))
        self.refused("check", says="State has no date")

    def test_record_mistakes_are_named(self) -> None:
        for old, new, says in (
            ("accepted, 2026-01-02, by Ann", "implemented", "its Status is"),
            ("accepted, 2026-01-02, by Ann", "accepted, 2026-01-02", "its Status is"),
            ("accepted, 2026-01-02, by Ann", "superseded by ADR-0009", "names ADR-0009"),
            ("by Ann", "by Ann; amends ADR-0009 §1", "names ADR-0009"),
            ("2026-01-02, by Ann", "2026-13-45, by Ann", "its Status is"),
            ("accepted, 2026-01-02, by Ann", "superseded by ADR-0001", "not another record"),
            ("ADR-0001:", "ADR-0002:", "its first line is"),
            ("## Options considered\n\nB.\n\n", "", "no `## Options considered`"),
            ("## Consequences", "## Open points\n\nX.\n\n## Consequences", "no longer proposed"),
        ):
            with self.subTest(new):
                self.write(self.root / "docs/adr/0001-one-queue.md", RECORD.replace(old, new))
                self.ok("index")
                self.refused("check", says=says)

    def test_a_record_and_the_one_that_supersedes_it_pass(self) -> None:
        self.write(self.root / "docs/adr/0001-one-queue.md",
                   RECORD.replace("accepted, 2026-01-02, by Ann", "superseded by ADR-0002"))
        self.write(self.root / "docs/adr/0002-two-queues.md",
                   RECORD.replace("ADR-0001:", "ADR-0002:").replace("by Ann", "by Ann;\nsupersedes ADR-0001"))
        self.ok("index")
        self.assertIn("by Ann; supersedes ADR-0001 |", (self.root / "docs/adr/README.md").read_text())
        self.ok("check")

    def test_a_proposed_record_says_alone_what_it_would_change(self) -> None:
        self.write(self.root / "docs/adr/0001-one-queue.md", RECORD)
        later = RECORD.replace("ADR-0001:", "ADR-0002:")
        self.write(self.root / "docs/adr/0002-two-queues.md",
                   later.replace("accepted, 2026-01-02, by Ann", "proposed, 2026-01-03; supersedes ADR-0001"))
        self.ok("index")
        self.ok("check")
        self.write(self.root / "docs/adr/0002-two-queues.md", later.replace("by Ann", "by Ann; supersedes ADR-0001"))
        self.ok("index")
        self.refused("check", says="whose own does not name ADR-0002")

    def test_a_chain_of_records_and_a_rejected_one_pass(self) -> None:
        for number, state in (("0001", "superseded by ADR-0002"), ("0002", "superseded by ADR-0003"),
                              ("0003", "accepted, 2026-01-04, by Ann; supersedes ADR-0002"),
                              ("0004", "rejected, 2026-01-05, by Ann; supersedes ADR-0003")):
            self.write(self.root / f"docs/adr/{number}-x.md", RECORD.replace("ADR-0001:", f"ADR-{number}:").replace(
                "accepted, 2026-01-02, by Ann", state))
        self.ok("index")
        self.ok("check")

    def test_two_records_cannot_both_supersede_one(self) -> None:
        for number, state in (("0001", "superseded by ADR-0003"),
                              ("0002", "accepted, 2026-01-03, by Ann; supersedes ADR-0001"),
                              ("0003", "accepted, 2026-01-04, by Ann; supersedes ADR-0001")):
            self.write(self.root / f"docs/adr/{number}-x.md", RECORD.replace("ADR-0001:", f"ADR-{number}:").replace(
                "accepted, 2026-01-02, by Ann", state))
        self.ok("index")
        self.refused("check", says="whose own does not name ADR-0002")
        amends = self.root / "docs/adr/0002-x.md"
        self.write(amends, amends.read_text().replace("supersedes ADR-0001", "amends ADR-0001 §1"))
        self.ok("index")
        self.ok("check")

    def test_a_status_ends_at_the_next_heading_or_field(self) -> None:
        for after in ("## Notes\n", "Deciders: Ann\n"):
            with self.subTest(after):
                self.write(self.root / "docs/adr/0001-one-queue.md", RECORD.replace("by Ann.\n", f"by Ann.\n{after}"))
                self.ok("index")
                self.assertIn("by Ann |", (self.root / "docs/adr/README.md").read_text())

    def test_records_older_than_the_form_are_not_held_to_it(self) -> None:
        self.write(self.root / "docs/adr/0001-old.md", "# Old\n\n## Status\n\nAccepted\n\nWe chose it.\n")
        self.write(self.root / "docs/adr/0002-one-queue.md", RECORD.replace("ADR-0001:", "ADR-0002:"))
        self.ok("index")
        self.refused("check", says="0001-old.md")
        self.assertIn("| Old | Accepted |", (self.root / "docs/adr/README.md").read_text())
        self.edit_manifest('name = "system"\n', 'name = "system"\nrecords_from = "0002"\n')
        self.ok("check")

    def test_an_index_written_by_hand_is_not_replaced(self) -> None:
        self.write(self.root / "docs/adr/README.md", "# Ours\n")
        self.refused("index", says="was written by hand")
        self.assertEqual((self.root / "docs/adr/README.md").read_text(), "# Ours\n")

    def test_a_broken_link_is_named_and_a_part_s_own_pages_are_left_to_it(self) -> None:
        self.write(self.root / "services/api/README.md", "[x](gone.md)\n")
        self.ok("check")
        self.write(self.root / "docs/a page.md", "[x](gone.md)\n")
        self.refused("check", says="docs/a page.md: broken link gone.md")
        self.write(self.root / "docs/a page.md", "`[x](gone.md)` [y](/guide) [z](<a page.md>) [w](system-map.md \"t\")\n")
        self.ok("check")
        self.write(self.root / "docs/a page.md", "Run `git log --\nx.py`, then `[t](gone.md)`.\n")
        self.ok("check")
        self.write(self.root / "docs/a page.md", "Run `git log --\nx.py`, then [t](gone.md) and `x`.\n")
        self.refused("check", says="broken link gone.md")
        self.write(self.root / "docs/a page.md", "[x](<no where.md>)\n")
        self.refused("check", says="broken link <no where.md>")

    def test_a_link_into_a_clone_holds_in_a_worktree_too(self) -> None:
        self.ok("clone")
        self.write(self.root / "docs/x.md", "[x](../repos/infra/README.md)\n")
        self.ok("check")
        self.commit(self.root)
        self.ok("worktree", "feat/x")
        self.ok("check", tree=self.root / "worktrees/system-feat-x")
        self.write(self.root / "worktrees/system-feat-x/docs/x.md", "[x](../repos/infra/gone.md)\n")
        self.refused("check", says="broken link", tree=self.root / "worktrees/system-feat-x")


class Repositories(System):
    def test_a_worktree_for_the_root_for_a_part_inside_and_for_one_outside(self) -> None:
        self.ok("clone")
        self.ok("worktree", "feat/x")
        self.assertIn("system-feat-y/services/api", self.ok("worktree", "feat/y", "api"))
        self.ok("worktree", "feat/z", "infra")
        for name in ("system-feat-x", "system-feat-y/services/api", "infra-feat-z"):
            self.assertTrue((self.root / "worktrees" / name).is_dir(), name)
        self.ok("worktree-remove", "feat/x")

    def test_uncommitted_work_is_never_removed(self) -> None:
        self.ok("clone")
        self.ok("worktree", "feat/x", "infra")
        tree = self.root / "worktrees/infra-feat-x"
        self.write(tree / "new.txt", "work\n")
        self.write(tree / ".env", "K=1\n")
        code, out = self.script("worktree-remove", "feat/x", "infra")
        self.assertTrue(code and "new.txt" in out and "env files, which would go with it:\n  .env\n" in out, out)
        self.refused("worktree-remove", "feat/x", "infra", "--drop-ignored", says="new.txt")
        self.assertTrue((tree / "new.txt").is_file())

    def test_any_ignored_file_stops_the_removal(self) -> None:
        self.ok("clone")
        self.ok("worktree", "feat/x", "infra")
        tree = self.root / "worktrees/infra-feat-x"
        self.write(tree / "secrets/model.bin", "weights\n")
        self.refused("worktree-remove", "feat/x", "infra", says="secrets/")
        self.ok("worktree-remove", "feat/x", "infra", "--drop-ignored")
        self.assertFalse(tree.exists())

    def test_what_a_tool_makes_again_does_not_stop_the_removal(self) -> None:
        self.ok("clone")
        self.ok("worktree", "feat/x", "infra")
        tree = self.root / "worktrees/infra-feat-x"
        self.write(tree / "node_modules/a/index.js", "x\n")
        self.write(tree / "cache/CACHEDIR.TAG", "x\n")
        self.ok("worktree-remove", "feat/x", "infra")

    def test_the_worktree_of_another_branch_is_left(self) -> None:
        self.ok("worktree", "feat/b-c")
        self.refused("worktree-remove", "feat-b/c", says="is on feat/b-c")
        self.refused("worktree", "feat-b/c", says="already exists, on feat/b-c")

    def test_a_default_branch_that_is_not_there_is_said(self) -> None:
        self.edit_manifest('default_branch = "main"\n\n', 'default_branch = "trunk"\n\n')
        self.refused("worktree", "feat/x", says="no commit on trunk")

    def test_a_clone_is_on_the_default_branch_of_the_manifest(self) -> None:
        run("git", "push", "-q", "origin", "main:develop", cwd=self.dir / "infra")
        self.edit_manifest('[parts.infra]\ndefault_branch = "main"', '[parts.infra]\ndefault_branch = "develop"')
        self.ok("clone")
        self.assertIn("infra: develop is current", self.ok("pull"))

    def test_a_failed_fetch_is_said(self) -> None:
        shutil.move(self.dir / "origins/system.git", self.dir / "gone.git")
        self.assertIn("fetch failed", self.ok("worktree", "feat/x"))
        self.refused("pull", says="fetch failed")

    def test_a_local_branch_ahead_of_origin_is_said(self) -> None:
        run("git", "commit", "-q", "--allow-empty", "-m", "chore: y", cwd=self.root)
        self.assertIn("1 commit(s) that origin/main lacks", self.ok("worktree", "feat/x"))

    def test_pull_and_status(self) -> None:
        self.ok("clone")
        self.assertIn("infra: main is current", self.ok("pull"))
        self.assertIn("infra", self.ok("status"))


if __name__ == "__main__":
    unittest.main()
