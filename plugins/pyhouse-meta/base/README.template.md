# <The system's name>

<What the system does and for whom.> This repository is where work on it starts: its parts, contracts, decisions and
work in progress.

## Set up

Needs git and Python 3.11 or later.

```
git clone <this repository> && cd <its folder>
scripts/workspace.py clone
scripts/workspace.py check
```

`clone` brings the parts that live in repositories of their own into `repos/`; `scripts/workspace.py --help` lists
the commands.

## Where to look

| To | Read |
| --- | --- |
| see what the system is made of | [parts.toml](parts.toml), [the system map](docs/system-map.md) |
| see what is being done | [active-work/](active-work/) |
| take a task | [backlog/](backlog/README.md) |
| learn why something is the way it is | [decision records](docs/adr/README.md) |
| change something | [workflows/changes](workflows/changes.md) |
