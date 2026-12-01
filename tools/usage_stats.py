#!/usr/bin/env python3
"""Count how Claude Code was used with the catalogue over a period, from the transcripts on this machine.

Reads `~/.claude/projects` and the local clones of the repositories the sessions worked in, without a
model and without fetching, and writes to `--out`:

- `STATS.md` and `stats.json` — every count below; these replace the transcripts, which Claude Code
  deletes after `cleanupPeriodDays` (30 unless set);
- `daily.csv` — one row per day and project, so that any later period can be summed from kept rows. Sessions
  and subagents are counted on every day they have a record, so their sum over days is not their number.

With `--digest <dir>` it also writes one text file per session — what the person wrote, what they were
asked and answered, what they refused or interrupted, which agents and skills ran and how each agent's
report began — for a reader who cannot read gigabytes of JSON. A digest can hold anything a person
typed or pasted: it belongs in a scratch directory, never in a repository.

    python3 tools/usage_stats.py --since 2026-11-25 --until 2026-12-02 --out <dir> --digest <scratch>
    python3 tools/usage_stats.py --since 2026-11-25 --list          # the sessions, nothing written
    python3 tools/usage_stats.py --since ... --out <dir> --daily <kept daily.csv>   # merge the rows

`--since` and `--until` are local dates, or dates with a time; `--until` is not included. A session is
counted by the part of it inside the period, and classed by the whole of it. Classes of session:

- `pyhouse`   — called a skill, an agent or a command of a pyhouse plugin;
- `catalogue` — ran in this repository: work on the catalogue, not with it;
- `headless`  — ran under a temporary directory: an experiment, counted but never a project;
- `other`     — none of these; its share says how much work goes past the catalogue.

How it counts, and what the numbers cannot say: a model response counts once, by message id, with the
largest value of each token field, for the first file it is seen in; a tool call and a person's message
count once by id. Active minutes are the sum of the gaps of five minutes or less between records, so a
long test run inside one call is not in them. The wait on a question runs from the question to the
answer and includes the time the person was away. Commits are those on the mainlines of the local clones
by committer date, by every author; a clone not fetched recently misses some. Money, the share of the
usage window and the person's reading time are not in the transcripts and are not guessed.

The transcripts' format is Claude Code's own and may change under any release. A field that is gone would count
as nothing, and a zero reads like a quiet week, so every run checks the shares of records that carry the fields
relied on (`CHECKS`). Below its floor, it says which, marks `STATS.md`, leaves `--daily` alone and exits 3. The
files of `--out` may then be written again once the script is mended; the transcripts last about 30 days. What no
share can show is a field that stays and means something else, and an event too rare for one — an interruption,
a compaction, a refusal: those show only beside the previous report.
"""

import argparse
import csv
import json
import os
import re
import statistics
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

PROJECTS = Path.home() / ".claude" / "projects"
TEMPORARY = ("/private/tmp/", "/private/var/", "/tmp/", "/var/folders/")
KINDS = ('"type":"user"', '"type":"assistant"', '"type":"system"', '"type":"attachment"')
TOKENS = ("output_tokens", "input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")
GAP = timedelta(minutes=5)
SWEEP = 10  # specs one commit may mark implemented and still be work done
PASTED = re.compile(r"<pasted_content.*?</pasted_content[^>]*>", re.S)
REMINDER = re.compile(r"<system-reminder>.*?</system-reminder>", re.S)
COMMAND = re.compile(r"<command-name>/?([\w:.-]+)</command-name>")
RECOMMENDED = re.compile(r"\((?:recommended|рекоменд\w*)\)", re.I)
MAINLINES = ("origin/main", "origin/master", "origin/develop", "main", "master", "develop")
CHECKS = (  # the share of records with what is relied on, its floor, and the fewest records that say anything
    ("lines that parse as JSON", "parsed", "lines", 0.99, 20),
    ("records with a timestamp", "stamped", "records", 0.95, 20),
    ("model responses with an id and token usage", "usage", "assistant", 0.95, 20),
    ("person's text records with an origin", "origin", "text", 0.6, 20),
    ("tool calls with a result", "results", "calls", 0.8, 50),
    ("Skill calls naming the skill", "skill_named", "skills", 0.95, 5),
    ("questions with an answer read", "answers", "asks", 0.3, 5),
    ("subagent files with a type", "typed", "subagents", 0.9, 10),
)
LINE_KINDS = (
    ("generated and data", re.compile(r"(^|/)(uv\.lock|poetry\.lock|package-lock\.json|pnpm-lock\.yaml|yarn\.lock)$"
                             r"|/generated/|\.(snap|svg|json|csv|tsv|lock)$")),
    ("specs", re.compile(r"(^|/)specs/.*\.md$")),
    ("docs", re.compile(r"\.mdx?$")),
    ("tests", re.compile(r"(^|/)tests?/|\.(test|spec)\.[tj]sx?$|(^|/)test_[^/]*$")),
    ("code", re.compile(r"\.(py|tsx?|jsx?|css|sql|proto|sh)$")),
    ("other", re.compile("")),
)


def git(cwd, *args):
    done = subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True, errors="replace")
    return done.stdout.strip() if done.returncode == 0 else ""


def git_log(cwd, *args):
    """Unlike `git`, which answers a question that may have no answer, this one fails aloud: an error must not
    become a zero in the numbers."""
    done = subprocess.run(["git", "-C", str(cwd), "log", *args], capture_output=True, text=True, errors="replace")
    if done.returncode:
        sys.exit(f"git log in {cwd}: {done.stderr.strip()}")
    return done.stdout.strip()


def local(stamp):
    return datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone()


def repository(cwd, cache={}):  # noqa: B006 - the default is the cache
    """The main checkout of the repository a directory is in, whichever worktree it is; None outside one."""
    if cwd not in cache:
        common = git(cwd, "rev-parse", "--path-format=absolute", "--git-common-dir") if os.path.isdir(cwd) else ""
        cache[cwd] = Path(common).parent if common.endswith("/.git") else None
    return cache[cwd]


def short(path):
    return str(path).replace(str(Path.home()), "~")


THIS = repository(str(Path(__file__).resolve().parent))


def text_of(content):
    if isinstance(content, str):
        return content
    return "\n".join(b.get("text", "") for b in content or [] if isinstance(b, dict) and b.get("type") == "text")


class Session:
    def __init__(self, sid):
        self.sid, self.cwd, self.title = sid, None, ""
        self.uses_pyhouse = False
        self.events = []  # (time, line of the digest)
        self.messages = []  # (time, words) the person wrote
        self.questions = []  # dict per question answered
        self.agents = []
        self.commands, self.denials = Counter(), Counter()
        self.interrupts = self.compactions = 0
        self.times = []

    @property
    def kind(self):
        if (self.cwd or "").startswith(TEMPORARY):
            return "headless"
        if THIS and self.cwd and (repository(self.cwd) == THIS or self.cwd.startswith(str(THIS))):
            return "catalogue"
        return "pyhouse" if self.uses_pyhouse else "other"

    @property
    def project(self):
        if self.kind == "headless":
            return "(temporary)"
        return short(repository(self.cwd or "") or self.cwd or "?")


def files(since):
    """Every file of every session that has a record late enough, the older ones too: they say what it is."""
    found, late = [], set()
    for path in PROJECTS.glob("*/**/*.jsonl"):
        parts = path.relative_to(PROJECTS).parts
        sub = "subagents" in parts
        if sub and not path.name.startswith("agent-") or not sub and len(parts) != 2:
            continue
        sid = parts[1].removesuffix(".jsonl")
        found.append((sub, str(path), sid))
        if path.stat().st_mtime >= since.timestamp():
            late.add(sid)
    return sorted(f for f in found if f[2] in late)  # main sessions first, so a message a fork repeats belongs to its parent


def lines(path):
    with open(path, errors="replace") as f:
        yield from f


def collect(since, until):
    sessions, responses, calls, seen, before = {}, {}, {}, set(), set()
    health, versions = Counter(), Counter()
    for sub, path, sid in files(since):
        session = sessions.setdefault(sid, Session(sid))
        agent = {"type": "main", "description": ""}
        if sub:
            try:
                meta = json.loads(Path(path.removesuffix(".jsonl") + ".meta.json").read_text())
            except (OSError, ValueError):
                meta = {}
            agent = {"type": meta.get("agentType") or "?", "description": meta.get("description") or ""}
            health.update(subagents=1, typed=int(agent["type"] != "?"))
        times, asked, report = [], {}, ""
        skills, tools = [], 0
        for line in lines(path):
            if not any(k in line for k in KINDS) and '"ai-title"' not in line:
                continue
            health["lines"] += 1
            try:
                r = json.loads(line)
            except ValueError:
                continue
            health["parsed"] += 1
            if r.get("type") in ("user", "assistant"):
                health.update(records=1, stamped=int(bool(r.get("timestamp"))))
            if r.get("type") == "ai-title" and not sub:
                session.title = r.get("aiTitle") or session.title
            stamp = r.get("timestamp")
            if not stamp or not sub and r.get("isSidechain"):
                continue
            message = r.get("message") or {}
            content = message.get("content")
            kind = r.get("type")
            # what a session is does not depend on the period: a kept row must not move when a week is recounted
            session.cwd = session.cwd or (None if sub else r.get("cwd"))
            session.uses_pyhouse |= agent["type"].startswith("pyhouse") or any(
                b.get("name") == "Skill" and str((b.get("input") or {}).get("skill")).startswith("pyhouse")
                for b in content if isinstance(b, dict)) if isinstance(content, list) else (
                kind == "user" and bool(re.search(r"<command-name>/?pyhouse", str(content))))
            when = local(stamp)
            if not since <= when < until:
                before.add(message.get("id"))  # a response belongs to the day of its first record
                continue
            versions[r.get("version") or "?"] += 1
            if kind == "assistant":
                usage = message.get("usage") or {}
                health.update(assistant=1, usage=int(bool(message.get("id")) and "output_tokens" in usage))
            if kind in ("user", "assistant"):
                times.append(when)
            if kind == "system" and r.get("subtype") == "compact_boundary" and not sub:
                session.compactions += 1
            if kind == "assistant" and message.get("id") and message["id"] not in before:
                usage = message.get("usage") or {}
                kept = responses.setdefault(message["id"], {
                    "sid": sid, "type": agent["type"], "when": when, "model": message.get("model"),
                    "path": path, **dict.fromkeys(TOKENS, 0)})
                if kept["path"] == path:
                    for field in TOKENS:
                        kept[field] = max(kept[field], usage.get(field) or 0)
            for block in content if isinstance(content, list) else []:
                if not isinstance(block, dict):
                    continue
                if block.get("type") == "text" and kind == "assistant":
                    report = block["text"]
                if block.get("type") == "tool_use" and block.get("id") not in calls:
                    name, given = block.get("name"), block.get("input") or {}
                    calls[block["id"]] = {"sid": sid, "name": name, "type": agent["type"], "when": when,
                                          "error": False, "answered": False, "skill": None}
                    tools += 1
                    health.update(calls=1, skills=int(name == "Skill"), asks=int(name == "AskUserQuestion"),
                                  skill_named=int(name == "Skill" and bool(given.get("skill"))))
                    if name == "Skill":
                        skill = given.get("skill") or "?"
                        calls[block["id"]]["skill"] = skill
                        skills.append(skill)
                        if not sub:
                            session.events.append((when, f"SKILL {skill}"))
                    elif name == "AskUserQuestion":
                        asked[block["id"]] = when
                    elif name == "SubagentHandback":
                        report = given.get("message") or report
                if block.get("type") == "tool_result" and (call := calls.get(block.get("tool_use_id"))):
                    health["results"] += not call["answered"]
                    call["answered"] = True
                if block.get("type") == "tool_result" and block.get("is_error"):
                    call = calls.get(block.get("tool_use_id"))
                    if call and call["sid"] == sid:
                        call["error"] = True
                answers = (r.get("toolUseResult") or {}).get("answers") if isinstance(
                    r.get("toolUseResult"), dict) else None
                if block.get("type") == "tool_result" and answers and block.get("tool_use_id") in asked:
                    put = asked.pop(block["tool_use_id"])
                    health["answers"] += 1
                    for n, q in enumerate(r["toolUseResult"].get("questions") or []):
                        answer = str(answers.get(q.get("question"), ""))
                        options = [o.get("label", "") for o in q.get("options") or []]
                        advised = [o for o in options if RECOMMENDED.search(o)]
                        session.questions.append({
                            "when": when, "wait": (when - put).total_seconds() / 60 if n == 0 else 0,
                            "recommended": bool(advised), "taken": answer in advised,
                            "own": bool(answer) and answer not in options})
                        session.events.append((when, f"QUESTION {q.get('question', '')[:600]}\n  OPTIONS "
                                               f"{' | '.join(options)}\n  ANSWER {answer[:600]}"))
            if r.get("toolDenialKind"):
                session.denials[r["toolDenialKind"]] += 1
                reason = content[0].get("content") if isinstance(content, list) and content and isinstance(
                    content[0], dict) else ""
                session.events.append((when, f"DENIED ({r['toolDenialKind']}, {agent['type']}) {str(reason)[:300]}"))
            person = None
            if not sub and kind == "user" and not r.get("isMeta") and not r.get("isCompactSummary"):
                person = REMINDER.sub("", text_of(content)).strip()
                if person and not person.startswith(("<", "[", "This session is being continued")):
                    health.update(text=1, origin=int(isinstance(r.get("origin"), dict)))
                if isinstance(r.get("origin"), dict) and r["origin"].get("kind") != "human":
                    person = None
            elif not sub and kind == "attachment":
                queued = r.get("attachment") or {}
                if queued.get("type") == "queued_command" and (queued.get("origin") or {}).get("kind") == "human":
                    person = text_of(queued.get("prompt")).strip()
            if not person or r.get("uuid") in seen:
                continue
            seen.add(r.get("uuid"))
            if person.startswith("[Request interrupted"):
                session.interrupts += 1
                session.events.append((when, "INTERRUPTED by the person"))
            elif named := COMMAND.search(person):
                session.commands[named[1]] += 1
                given = re.search(r"<command-args>(.*?)</command-args>", person, re.S)
                session.events.append((when, f"COMMAND /{named[1]} {given[1].strip()[:600] if given else ''}"))
            elif not person.startswith(("<", "Another Claude session", "This session is being continued")):
                typed = PASTED.sub("[pasted]", person)
                session.messages.append((when, len(PASTED.sub("", person).split())))
                session.events.append((when, f"PERSON {typed[:2000]}"))
        if not times:
            continue
        times.sort()
        active = sum(((b - a) for a, b in zip(times, times[1:], strict=False) if b - a <= GAP), timedelta())
        days = defaultdict(float)  # a gap across midnight belongs to neither day
        for a, b in zip(times, times[1:], strict=False):
            days[f"{a:%Y-%m-%d}"] += (b - a).total_seconds() / 60 if b - a <= GAP and a.date() == b.date() else 0
        days[f"{times[-1]:%Y-%m-%d}"] += 0
        session.agents.append({**agent, "start": times[0], "end": times[-1], "calls": tools, "skills": skills,
                               "days": days, "active": active.total_seconds() / 60})
        session.times += (times[0], times[-1])
        if sub:
            took = (times[-1] - times[0]).total_seconds() / 60
            session.events.append((times[-1], f"AGENT {agent['type']}: {agent['description']} — {took:.0f} min, "
                                   f"skills {', '.join(sorted(set(skills))) or 'none'}\n  REPORT {report[:500]}"))
    return {k: s for k, s in sessions.items() if s.times}, responses, calls, health, versions


def unhealthy(health, read):
    """What of the format relied on is missing from this period's transcripts, in words; empty when nothing is."""
    problems = [f"{what}: {health[part]} of {health[whole]}, expected at least {floor:.0%}"
                for what, part, whole, floor, fewest in CHECKS
                if health[whole] >= fewest and health[part] < floor * health[whole]]
    if read and not health["records"]:
        problems.insert(0, f"{read} transcripts are recent enough and no record was recognised in them")
    return problems


def may_be_replaced(out):
    """Numbers already kept are replaced only where the run that wrote them said they were not to be trusted."""
    try:
        return bool(json.loads((out / "stats.json").read_text())["health"]["problems"])
    except (OSError, ValueError, KeyError):
        return not (out / "STATS.md").exists()


def repositories(sessions):
    found = set()
    for s in sessions.values():
        if s.kind in ("pyhouse", "catalogue") and (top := repository(s.cwd or "")):
            found.add(top)
            for nested in top.glob("*/*/.git"):  # a repository that holds clones of others
                if nested.is_dir():
                    found.add(nested.parent)
    return sorted(found)


def named(top):
    """A name that does not depend on which clone was read: the last two parts of the origin's path."""
    origin = git(top, "remote", "get-url", "origin").removesuffix(".git")
    return "/".join(re.split(r"[/:]", origin)[-2:]) if origin else short(top)


def one_clone_each(tops):
    """Of several clones of one repository, the one fetched last: a commit must not count twice."""
    best = {}
    for top in tops:
        fetched = top / ".git" / "FETCH_HEAD"
        age = fetched.stat().st_mtime if fetched.exists() else 0
        origin = git(top, "remote", "get-url", "origin").removesuffix(".git") or str(top)
        if origin not in best or age > best[origin][0]:
            best[origin] = (age, top)
    return sorted(top for _, top in best.values())


def implemented(top, refs, window):
    """The specs marked implemented in the period, and those marked by a commit that marked many at once:
    such a commit is a sweep over old specs, not work done in the period."""
    marked, swept = set(), set()
    log = git_log(top, "--no-merges", "-M", "-p", "-U0", "--format=tformat:@@commit", *window, *refs, "--", "*specs/*.md")
    for commit in log.split("@@commit\n")[1:]:
        found = {part.split("\n", 1)[0].rsplit("/", 1)[-1] for part in commit.split("diff --git ")[1:]
                 if re.search(r"(?mi)^\+[^a-z\n]*status[^a-z\n]+implemented\b", part)}
        (marked if len(found) <= SWEEP else swept).update(found)
    return marked, swept - marked


def git_numbers(tops, since, until):
    rows, window = [], (f"--since={since.isoformat()}", f"--until={until.isoformat()}")
    for top in tops:
        refs = [r for r in MAINLINES if git(top, "rev-parse", "-q", "--verify", r)]
        if not refs:
            continue
        row = {"repository": named(top), "commits": 0, "merges": 0, "added": Counter(), "deleted": 0,
               "types": Counter(), "authors": Counter(), "days": Counter(), "tags": [], "specs": 0}
        for line in git_log(top, "--no-merges", "--numstat", "--format=@%an|%cs|%s", *window, *refs).splitlines():
            if line.startswith("@"):
                author, day, subject = line[1:].split("|", 2)
                row["commits"] += 1
                row["authors"][author] += 1
                row["days"][day] += 1
                typed = re.match(r"(\w+)(\([^)]*\))?!?:", subject)
                row["types"]["revert" if subject.startswith("Revert") else typed[1] if typed else "untyped"] += 1
            elif line.count("\t") >= 2:
                plus, minus, name = line.split("\t", 2)
                if plus != "-":
                    row["added"][next(k for k, p in LINE_KINDS if p.search(name))] += int(plus)
                    row["deleted"] += int(minus)
        row["merges"] = len(git_log(top, "--merges", "--format=%h", *window, *refs).split())
        marked, swept = implemented(top, refs, window)
        row["specs"], row["specs_swept"] = len(marked), len(swept)
        for line in git(top, "for-each-ref", "--format=%(refname:short)|%(creatordate:iso-strict)", "refs/tags").splitlines():
            tag, _, stamp = line.partition("|")
            if stamp and since <= local(stamp) < until:
                row["tags"].append(tag)
        fetched = top / ".git" / "FETCH_HEAD"
        row["fetched"] = datetime.fromtimestamp(fetched.stat().st_mtime).strftime("%m-%d %H:%M") if fetched.exists() else "never"
        if row["commits"] or row["merges"] or row["tags"]:
            rows.append(row)
    return rows


def summarise(sessions, responses, calls):
    def tokens(key):
        out = defaultdict(Counter)
        for m in responses.values():
            if m["sid"] in sessions:
                out[key(m)].update({"responses": 1, **{f: m[f] for f in TOKENS}})
        return {k: dict(v) for k, v in out.items()}

    agents = [(s, a) for s in sessions.values() for a in s.agents]
    subs = [a for _, a in agents if a["type"] != "main"]
    now = peak = 0
    peak_at = None
    for when, step in sorted([(a["start"], 1) for a in subs] + [(a["end"], -1) for a in subs], key=lambda e: (e[0], e[1])):
        now += step
        if now > peak:
            peak, peak_at = now, when
    runs = defaultdict(list)
    for _, a in agents:
        runs[a["type"]].append(a)
    mine = [c for c in calls.values() if c["sid"] in sessions]
    questions = [q for s in sessions.values() for q in s.questions]
    advised = [q for q in questions if q["recommended"]]
    return {
        "sessions_by_kind": dict(Counter(s.kind for s in sessions.values())),
        "sessions": len(sessions), "subagents": len(subs),
        "peak_parallel_subagents": peak, "peak_at": peak_at.isoformat() if peak_at else None,
        "messages": sum(len(s.messages) for s in sessions.values()),
        "words": sum(w for s in sessions.values() for _, w in s.messages),
        "interrupts": sum(s.interrupts for s in sessions.values()),
        "compactions": sum(s.compactions for s in sessions.values()),
        "questions": len(questions), "questions_with_recommendation": len(advised),
        "recommendation_taken": sum(q["taken"] for q in advised),
        "own_answer": sum(q["own"] for q in questions),
        "question_wait_minutes": {
            "sum": round(sum(q["wait"] for q in questions)),
            "median": round(statistics.median([q["wait"] for q in questions if q["wait"]] or [0]), 1)},
        "denials": dict(sum((s.denials for s in sessions.values()), Counter())),
        "commands": dict(sum((s.commands for s in sessions.values()), Counter()).most_common()),
        "tool_calls": len(mine), "tool_errors": sum(c["error"] for c in mine),
        "tools": dict(Counter(c["name"] for c in mine).most_common(20)),
        "skills": {f"{t} | {k}": n for (t, k), n in Counter(
            (c["type"], c["skill"]) for c in mine if c["skill"]).most_common()},
        "agents": {t: {
            "runs": len(v), "active_minutes": round(sum(a["active"] for a in v)),
            "median_minutes": round(statistics.median((a["end"] - a["start"]).total_seconds() / 60 for a in v), 1),
            "calls": sum(a["calls"] for a in v)} for t, v in sorted(runs.items(), key=lambda i: -len(i[1]))},
        "tokens": tokens(lambda m: "total").get("total", {}),
        "tokens_by_kind": tokens(lambda m: sessions[m["sid"]].kind),
        "tokens_by_project": tokens(lambda m: sessions[m["sid"]].project),
        "tokens_by_agent": tokens(lambda m: m["type"]),
        "tokens_by_model": tokens(lambda m: m["model"] or "?"),
        "tokens_by_day": tokens(lambda m: m["when"].strftime("%Y-%m-%d")),
    }


def daily(sessions, responses, calls, commits):
    rows = defaultdict(Counter)
    for s in sessions.values():
        for when, words in s.messages:
            rows[(f"{when:%Y-%m-%d}", s.project, s.kind)].update(messages=1, words=words)
        for q in s.questions:
            rows[(f"{q['when']:%Y-%m-%d}", s.project, s.kind)].update(questions=1, question_wait_min=q["wait"])
        for a in s.agents:
            for day, minutes in a["days"].items():
                rows[(day, s.project, s.kind)].update(
                    {"sessions" if a["type"] == "main" else "subagents": 1, "active_min": minutes})
    for m in responses.values():
        if m["sid"] in sessions:
            s = sessions[m["sid"]]
            rows[(f"{m['when']:%Y-%m-%d}", s.project, s.kind)].update({f: m[f] for f in TOKENS})
    for c in calls.values():
        if c["sid"] in sessions:
            s = sessions[c["sid"]]
            rows[(f"{c['when']:%Y-%m-%d}", s.project, s.kind)].update(
                tool_calls=1, pyhouse_skills=int((c["skill"] or "").startswith("pyhouse")))
    for row in commits:
        for day, n in row["days"].items():
            rows[(day, row["repository"], "git")].update(commits=n)
    return rows


DAILY = ("date", "project", "kind", "sessions", "subagents", "messages", "words", "questions", "question_wait_min",
         "active_min", "tool_calls", "pyhouse_skills", *TOKENS, "commits")


def write_daily(path, rows, since, until, merge_from=None):
    """Write the rows; a kept row of a day inside the period is replaced, one outside it is kept, and so is the
    commit count of a repository no session of this period led to."""
    kept = {}
    if merge_from and merge_from.exists():
        with merge_from.open(newline="") as f:
            for old in csv.DictReader(f):
                if old["kind"] == "git" or not f"{since:%Y-%m-%d}" <= old["date"] <= f"{until - timedelta(seconds=1):%Y-%m-%d}":
                    kept[(old["date"], old["project"], old["kind"])] = old
    for (day, project, kind), v in rows.items():
        kept[(day, project, kind)] = {"date": day, "project": project, "kind": kind,
                                      **{f: round(v.get(f, 0)) for f in DAILY[3:]}}
    with path.open("w", newline="") as f:
        out = csv.DictWriter(f, DAILY, lineterminator="\n")
        out.writeheader()
        out.writerows(kept[k] for k in sorted(kept))


def table(head, rows):
    lines = ["| " + " | ".join(head) + " |", "|---|" + "---:|" * (len(head) - 1)]
    return "\n".join(lines + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])


def millions(n):
    return f"{n / 1e6:.2f}"


def token_table(name, data, by_key=False):
    order = sorted(data) if by_key else sorted(data, key=lambda k: -data[k].get("output_tokens", 0))
    return table([name, "responses", "output, M", "uncached in, M", "cache write, M", "cache read, M"],
                 [[k, data[k]["responses"], *(millions(data[k][f]) for f in TOKENS)] for k in order])


def markdown(stats, commits, sessions, since, until, oldest):
    problems = stats["health"]["problems"]
    n, t = stats["all"], stats["all"]["tokens"]
    taken, advised = n["recommendation_taken"], n["questions_with_recommendation"]
    out = [f"# Usage {since:%Y-%m-%d %H:%M} … {until:%Y-%m-%d %H:%M} ({since:%Z})\n",
           "Written by `tools/usage_stats.py`; its docstring says how each number is counted. "
           "Machine-readable: `stats.json`.\n"]
    if problems:
        out.append("**Do not trust these numbers: the transcripts' format has probably changed.**\n\n"
                   + "\n".join(f"- {p}" for p in problems) + "\n")
    if since < oldest:
        out.append(f"**The oldest transcript left is of {oldest:%Y-%m-%d}: days before it are incomplete.**\n")
    facts = [
        ["sessions: with pyhouse / on the catalogue / without / headless",
         " / ".join(str(n["sessions_by_kind"].get(k, 0)) for k in ("pyhouse", "catalogue", "other", "headless"))],
        ["subagents / peak at once", f"{n['subagents']} / {n['peak_parallel_subagents']}"],
        ["messages from the person / words", f"{n['messages']} / {n['words']}"],
        ["questions answered / recommended option taken / answered in own words",
         f"{n['questions']} / {taken} of {advised} / {n['own_answer']}"],
        ["wait on questions: sum / median, min",
         f"{n['question_wait_minutes']['sum']} / {n['question_wait_minutes']['median']}"],
        ["interrupted / compactions", f"{n['interrupts']} / {n['compactions']}"],
        ["Claude Code versions (records)",
         ", ".join(f"{k} ({v})" for k, v in stats["health"]["versions"].items()) or "none"],
        ["denied calls", ", ".join(f"{k} {v}" for k, v in n["denials"].items()) or 0],
        ["tool calls / errors", f"{n['tool_calls']} / {n['tool_errors']}"],
        ["tokens, M: output / cache write / cache read",
         " / ".join(millions(t.get(f, 0)) for f in ("output_tokens", "cache_creation_input_tokens",
                                                   "cache_read_input_tokens"))],
        ["commits / merges / specs implemented / tags",
         f"{sum(r['commits'] for r in commits)} / {sum(r['merges'] for r in commits)} / "
         f"{sum(r['specs'] for r in commits)} / {sum(len(r['tags']) for r in commits)}"],
    ]
    out += ["## In short\n", table(["what", "how many"], facts),
            "\n## Tokens\n\n### By class\n", token_table("class", n["tokens_by_kind"]),
            "\n### By project\n", token_table("project", n["tokens_by_project"]),
            "\n### By agent\n", token_table("agent", n["tokens_by_agent"]),
            "\n### By model\n", token_table("model", n["tokens_by_model"]),
            "\n### By day\n", token_table("day", n["tokens_by_day"], by_key=True),
            "\n## Agents\n", table(["type", "runs", "median min start to end", "active min", "calls"], [
                [k, v["runs"], v["median_minutes"], v["active_minutes"], v["calls"]] for k, v in n["agents"].items()]),
            "\n## Skills loaded (agent, skill, times)\n",
            table(["agent", "skill", "times"], [[*k.split(" | "), v] for k, v in n["skills"].items()]),
            "\n## Commands typed\n", table(["command", "times"], n["commands"].items()),
            "\n## Tools\n", table(["tool", "calls"], n["tools"].items())]
    if commits:
        kinds = [k for k, _ in LINE_KINDS]
        out += ["\n## Commits on the mainlines of local clones\n",
                table(["repository", "commits", "merges", "specs", *("+" + k for k in kinds), "deleted", "fetched"], [
                    [r["repository"], r["commits"], r["merges"], r["specs"], *(r["added"][k] for k in kinds),
                     r["deleted"], r["fetched"]] for r in commits]),
                "", table(["repository", "types", "authors", "tags"], [
                    [r["repository"], ", ".join(f"{k} {v}" for k, v in r["types"].most_common()),
                     ", ".join(f"{k} {v}" for k, v in r["authors"].most_common()), ", ".join(r["tags"])]
                    for r in commits])]
    out += ["\n## Sessions\n", table(
        ["session", "class", "project", "start", "active min", "subagents", "messages", "questions", "title"],
        [[s.sid[:8], s.kind, s.project, f"{min(s.times):%m-%d %H:%M}",
          round(sum(a["active"] for a in s.agents if a["type"] == "main")),
          sum(a["type"] != "main" for a in s.agents), len(s.messages), len(s.questions), s.title.replace("|", "/")]
         for s in sorted(sessions.values(), key=lambda s: min(s.times)) if s.kind != "headless"])]
    return "\n".join(out) + "\n"


def write_digests(directory, sessions):
    directory.mkdir(parents=True, exist_ok=True)
    sizes = []
    for s in sessions.values():
        if s.kind not in ("pyhouse", "catalogue"):
            continue
        lines = [f"session {s.sid} | {s.kind} | {s.project} | {s.title}\n"]
        for when, event in sorted(s.events, key=lambda e: e[0]):
            lines.append(f"[{when:%m-%d %H:%M}] {event}")
        path = directory / f"{s.kind}-{min(s.times):%m%d-%H%M}-{s.sid[:8]}.txt"
        path.write_text("\n".join(lines) + "\n")
        sizes.append((path.name, path.stat().st_size))
    return sizes


def moment(text):
    return datetime.fromisoformat(text).astimezone()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--since", type=moment, required=True, help="local date or date and time, included")
    parser.add_argument("--until", type=moment, default=datetime.now().astimezone(), help="not included; now unless given")
    parser.add_argument("--out", type=Path, help="where STATS.md, stats.json and daily.csv go")
    parser.add_argument("--daily", type=Path, help="a kept daily.csv to merge the period's rows into, in place")
    parser.add_argument("--digest", type=Path, help="a scratch directory for the per-session digests")
    parser.add_argument("--list", action="store_true", help="print the sessions and write nothing")
    args = parser.parse_args()
    if not args.list and not args.out:
        parser.error("--out is required unless --list is given")
    if args.daily and (args.since.time() != datetime.min.time() or args.until.time() != datetime.min.time()):
        parser.error("--daily replaces whole days, so --since and --until must be dates without a time")

    stamps = [p.stat().st_mtime for p in PROJECTS.glob("*/*.jsonl")]
    oldest = datetime.fromtimestamp(min(stamps)).astimezone() if stamps else args.until
    if args.daily and args.daily.exists() and args.since < oldest:
        parser.error(f"transcripts before {oldest:%Y-%m-%d %H:%M} are gone: kept rows of {args.daily} would be "
                     "replaced by emptier ones; start later, or leave --daily out")
    if args.out and not may_be_replaced(args.out):
        parser.error(f"{args.out} already holds a report; give another directory")
    sessions, responses, calls, health, versions = collect(args.since, args.until)
    problems = unhealthy(health, len(files(args.since)))
    for problem in problems:
        print(f"FORMAT: {problem}", file=sys.stderr)
    if args.list:
        for s in sorted(sessions.values(), key=lambda s: min(s.times)):
            print(f"{min(s.times):%m-%d %H:%M} {s.kind:9} {s.sid[:8]} {s.project} — {s.title}")
        return
    commits = git_numbers(one_clone_each(repositories(sessions)), args.since, args.until)
    stats = {"since": args.since.isoformat(), "until": args.until.isoformat(),
             "oldest_transcript": oldest.isoformat(),
             "health": {"problems": problems, "counts": dict(health), "versions": dict(sorted(
                 versions.items(), key=lambda v: [int(n) for n in re.findall(r"\d+", v[0])]))},
             "all": summarise(sessions, responses, calls),
             "with_pyhouse": summarise({k: s for k, s in sessions.items() if s.kind == "pyhouse"}, responses, calls),
             "git": [{**r, "added": dict(r["added"])} for r in commits]}
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1) + "\n")
    (args.out / "STATS.md").write_text(markdown(stats, commits, sessions, args.since, args.until, oldest))
    rows = daily(sessions, responses, calls, commits)
    write_daily(args.out / "daily.csv", rows, args.since, args.until)
    if args.daily and not problems:
        write_daily(args.daily, rows, args.since, args.until, merge_from=args.daily)
    print(f"{len(sessions)} sessions {stats['all']['sessions_by_kind']}, {stats['all']['subagents']} subagents, "
          f"{stats['all']['messages']} messages; oldest transcript {oldest:%Y-%m-%d}")
    print(f"numbers: {args.out}")
    if args.digest:
        sizes = write_digests(args.digest, sessions)
        print(f"digests: {args.digest} — {len(sizes)} files, {sum(n for _, n in sizes) // 1024} KB")
    if problems:
        sys.exit(3)


if __name__ == "__main__":
    sys.exit(main())
