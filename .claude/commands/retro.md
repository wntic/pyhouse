---
description: Analyse how the catalogue was used over a period — what worked, what did not, ideas, numbers — and keep the report and the numbers in the lab repository
argument-hint: "[days, or from..to as dates; nothing for the time since the last report]"
---

Report on how the maintainer worked with pyhouse over the period `$ARGUMENTS`, from the session transcripts
and the local clones. The numbers are counted by a script and the reading is done by `retro-analyst`
subagents; this command resolves the period, merges what they return and writes the report. Run weekly,
and no less than monthly: Claude Code deletes transcripts after about 30 days, and only what a report kept
survives them.

The report names real projects and people, so **nothing of it goes into this repository**: it lives in the
private lab repository, `LAB` below, and is written in Russian like the rest of it. Its `CLAUDE.md` fixes the layout:
read it before writing there.

## 1. Resolve the period and the places

```bash
MAIN=$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")   # also right in a worktree
LAB=$MAIN/.lab; git -C "$LAB" status -sb; tail -5 "$LAB/retro/README.md"
```

- If `LAB` is missing, stop and say so. If the table in `retro/README.md` has no row,
  this is the first report; what stands above the table holds for every report.
- The period is whole local days and ends before today, so that a day is never counted half. `$ARGUMENTS`:
  a number of days, or `from..to` with `to` not included. Empty: from where the last report ended, or the
  last 7 days for the first one.
- Say the period in one line. If the last report ended more than 25 days ago, say which days may be lost.

## 2. Count

```bash
OUT=$LAB/retro/<from>_<last day>; SCRATCH=<your scratchpad>/retro   # last day = <to> - 1: both days are in it
python3 tools/usage_stats.py --since <from> --until <to> --out "$OUT/data" \
    --daily "$LAB/retro/daily.csv" --digest "$SCRATCH"
```

Read `STATS.md` in full. A digest never leaves the scratchpad. If `OUT` already holds a report, its folder
takes a suffix (`<from>_<last day>-2`); a kept report is never overwritten. If the script fails, stop: do not count by
hand. **Exit 3** means it no longer recognises the transcripts: the lines that begin with `FORMAT:` say what is missing.
Stop there too, start no agent — the digests are built by the same script — and tell the maintainer; `daily.csv` was
left alone, and the same command writes the numbers again once the script is mended, for about 30 days.

`git fetch` nothing. `STATS.md` shows when each clone was last fetched; where that is before the period's
end, its commits are incomplete, and the report says so.

## 3. Read

Start `retro-analyst` subagents, in parallel, one per lens. Give each the `STATS.md` path, the digest files,
the previous report's path and the root. The sizes come from the script's last line and `ls -l`:

- **up to 400 KB of digests** — three agents, one per lens, each reading all of them;
- **more** — the lens 2 and 3 agents get the `PERSON`, `AGENT` and `SKILL` lines by grep and open a file
  where a claim needs it, and only lens 1 reads the largest sessions whole. Still three agents. Tell the
  maintainer the size in one line before starting, and that the numbers alone are already kept.
- **no session with pyhouse in the period** — no agents: the report is the numbers and one sentence.

This and one verifier are all the agents a report uses. Each draws on the usage window, so none is added
or rerun without asking.

## 4. Verify

Start one more `retro-analyst` in **verify** mode with every claim and idea. Drop the refuted ones, take the
reworded ones as reworded, and keep the refuted ones with their reasons in `data/reports/`, so a wrong refutation
can be overruled.

## 5. Check what was expected

Two kinds of text in this repository wait for evidence that only use gives: `It worked if` and `Reverse by`
conditions in `DECISIONS.md`, and `Close unbuilt if` and `It worked if` in `.claude/backlog.md`. For each the
period has evidence on — a session that met the case — say which way it points, and cite it. Skip those it has
none on; list them by number in one line. Follow the ideas of the previous report the same way: done, refused,
seen again, not seen.

## 6. Write the report

`$OUT/README.md`, under ~150 lines, in this order:

1. **Оценка мейнтейнера** — empty for now, filled in step 7; whoever reads the report later reads it first.
2. **Коротко** — three to six sentences: what the period was, what went well, what did not.
3. **Цифры** — ten or so numbers that tell the period, beside the previous report's, and any that fits no
   table but is worth keeping for later (a record, a pace, a share). Numbers come from `STATS.md`, unrounded
   in meaning: no money, no "hours saved", nothing the script or an agent did not count.
4. **Сработало** and **Не сработало** — confirmed claims, strongest first, each with its evidence and whether
   it is checked or a judgement. A deliberate price, where the sessions show the maintainer chose it, is named
   as that and not as a failure.
5. **Что повторяется** — what an earlier report already said and this period shows again. This section decides
   more than any single claim.
6. **Идеи** — each with what it answers, the smallest change, where it belongs, what speaks against it, and what
   would show it worked. Ones for the maintainer's own way of working are as welcome as ones for a skill.
7. **Ожидания** — step 5.
8. **Чего отчёт не знает** — unfetched clones, deleted transcripts, sessions outside the machine, what rests on
   one case.

The agents' answers go as they came, the refutations among them, to `$OUT/data/reports/`, with any secret value
removed. Then add a row to `retro/README.md` — the day it was written, the
period linked to its folder, the period in a few words, then from `with_pyhouse` in `stats.json` sessions,
messages and output tokens, specs implemented, and the strongest point — newest last. Every report gets one,
one with no reading too.

## 7. Present, and take the verdict

Show the report's «Коротко», the numbers beside the previous period's, the top of each list and the ideas.
Where a chart tool is available and three or more reports or weeks of `daily.csv` exist, chart the trend.
Then ask the maintainer two things together: what in it is wrong or was a deliberate choice, and which
ideas to take further. Write the answer into «Оценка мейнтейнера» in their terms, then:

- an idea they take for the catalogue becomes a **Proposed** entry in `.claude/backlog.md`, on a branch of
  its own, generalised: no project, person or number that identifies one. It is not written before they say so;
- one they take for themselves stays in the report; one they refuse is marked refused, with the reason.

Commit the `LAB` paths of this report alone — other sessions work there — once the maintainer has seen it:
`docs(retro): <period>`, and push it; that needs no question.
