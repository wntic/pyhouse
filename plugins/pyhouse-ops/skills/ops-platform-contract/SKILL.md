---
name: ops-platform-contract
description: Use when a service is being prepared to run on a shared platform, or its operations are reviewed — what it grows on disk and where that stops, the metrics it exposes and whether anything collects them, its alerts, the backups of the state it keeps, the identities it holds in a store, and what it exposes beyond the cluster — in a repository of any language. Owns a bound on every writer that grows, set before the platform's own limit and alerted before it is reached, a metric that is collected and alerted on rather than only exposed, alerts whose severity decides who is woken and whose text says where, backups kept outside the store's failure domain and counted only once a restore has worked, an identity per service whose grants to others come from the owner's migrations, and nothing exposed without a named consumer, its own authentication and an allowlist. How the service is deployed is `ops-deploy`; the package is `ops-deploy-package`. - Also when asked for a ServiceMonitor, alert rules, log or metric retention, a disk filling up, a backup schedule, a database user for a new service, read access for another team, or exposing a service or a store outside the cluster.
---

# Ops — Platform Contract

What a running service owes the platform that hosts it, and the platform's stores, monitoring and network
that it relies on. None of it shows in a test or a deploy that succeeds: a disk with no bound fills up
months later, a metric nobody collects never alerts, a backup nobody restored turns out empty. So every
rule here is something that has to be stated and checked deliberately.

## When to use vs. neighbours

- The job that deploys the service, the secrets it writes and the values per environment → `ops-deploy`.
- The package's processes, their security level and placement → `ops-deploy-package`.
- What the program logs and in which shape → the ecosystem's logging rules; for a Python service,
  `python-logging`, in the `pyhouse-universal` plugin.
- How the program's own data access and migrations behave → the store's data-access rules; for a Python
  service, `persistence`.

## Rules

1. **Every writer that grows has its own bound, and the bound stops it before the platform's own limit
   does.** Data, a write-ahead log a replica holds, metrics, logs and audit or system tables each get a
   retention or a free-space floor. Where the volume does not enforce its size, the bound is all there
   is. The floor stops writes before the platform starts evicting from the node or the shared disk
   fills. An alert fires before the first bound is reached, at a threshold named beside it. A
   store's own system logs can grow faster than its data.
2. **A metric the service exposes is collected, and its absence alerts.** Exposing an endpoint observes
   nothing until the monitoring stack scrapes it. Scraping is declared in the form and with the selector
   that stack watches. After the declaration lands, the target is seen up in the stack. A monitor whose
   selector matches no service fails silently, and so a rule alerting on the target's absence goes
   with it.
3. **Every alert carries a severity that decides whether a person is told, and a summary that says
   where.** The namespace, the instance and what to look at are in its text. It fires only after a
   window long enough to skip a blip. An alert that only duplicates one the stack already ships is
   replaced by raising the shipped one's severity.
4. **Every store with state is backed up continuously to storage that shares no failure domain with it,
   and a backup counts only once a restore from it has worked.** A backup that fails, or one older than
   its schedule allows, alerts. A store whose backup has never been restored is recorded as unbacked
   until it has.
5. **Each service has its own identities in a store, and holds no credential borrowed from another
   system.** Read access a second service needs to this service's objects is granted by the migrations
   that own those objects, once the platform has created the reader's role, never by a platform job
   reaching into the store after the fact.
6. **Nothing listens beyond the platform unless a named consumer needs it, and every exposure carries its
   own authentication and a source allowlist.** A store or an admin interface stays internal by
   default. An exposed one admits only the addresses or paths that consumer uses, at the narrowest
   layer available. Inside the platform, a store admits only the workloads that use it. An allowlist
   meant to live in a firewall elsewhere does not narrow a port opened to every address.

## Hard stops

- Asked for the deploy job or the secrets it writes → stop, use `ops-deploy`.
- Asked for the package's containers, security context or placement → stop, use `ops-deploy-package`.
