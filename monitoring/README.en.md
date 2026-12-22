<!-- lawwatch: written from data/checks by the check trail; edit the records, not this page -->

# Monitoring: what is read and what came of it

[Slovenščina](README.md)

How global-law monitors every country: [global-law monitoring/](https://github.com/lexifina/global-law/tree/main/monitoring). This page is the same for Slovenia only: every time an official source is read, when, and what came of it (acts added, changed and removed). The machine-readable form is [data/checks/](../data/checks/) (JSON Lines, schema `lexifina-check/1`), in `git log` as `Kind: check` commits, and month by month in [checks/](checks/).

**Last check:** 2026-12-22 05:18 UTC, PISRS: Register of regulations and the Uradni list RS: 67 addresses read; 0 added, 0 changed, 0 removed; no change; 36 not published, 0 of them with no reason. Flags: `publish-lag`.

## Sources

| Source | Folders | How often | Last successful check | Last result | State |
| --- | --- | --- | --- | --- | --- |
| [PISRS: Register of regulations and the Uradni list RS](https://pisrs.si) | `ustava/`, `zakon/`, `uredba/`, `pravilnik/`, `sklep/` | daily | 2026-12-22 05:18 UTC | no change | watched: PISRS lists its whole register only through its developer API, which needs a key; this reads the interface behind its website, one request every 2 seconds |
| [Uradni list RS: the gazette's own site (uradni-list.si)](https://www.uradni-list.si) |  | — | — | — | closed source: it holds the issues to 28 February 2026; later issues are published on PISRS, read above |

## The last 30 days

| Started (UTC) | Source | Read | Added | Changed | Removed | Not published (no reason) | Result | Commits |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| [2026-12-22 05:16](checks/2026-12.md#si-pisrs-20261222t051600z) | pisrs | 67 | 0 | 0 | 0 | 36 (0) | no change `publish-lag` | — |
| [2026-12-21 05:16](checks/2026-12.md#si-pisrs-20261221t051630z) | pisrs | 67 | 0 | 0 | 0 | 36 (0) | no change `publish-lag` | — |
| [2026-12-20 05:14](checks/2026-12.md#si-pisrs-20261220t051400z) | pisrs | 67 | 0 | 0 | 0 | 36 (0) | no change `publish-lag` | — |
| [2026-12-19 05:17](checks/2026-12.md#si-pisrs-20261219t051708z) | pisrs | 72 | 5 | 1 | 0 | 36 (0) | changes found `publish-lag` | — |
| [2026-12-18 05:16](checks/2026-12.md#si-pisrs-20261218t051648z) | pisrs | 67 | 0 | 0 | 0 | 31 (0) | no change `publish-lag` | — |
| [2026-12-17 05:15](checks/2026-12.md#si-pisrs-20261217t051550z) | pisrs | 67 | 0 | 0 | 0 | 31 (0) | no change `publish-lag` | — |
| [2026-12-16 05:15](checks/2026-12.md#si-pisrs-20261216t051533z) | pisrs | 67 | 0 | 0 | 0 | 31 (0) | no change `publish-lag` | — |
| [2026-12-15 05:20](checks/2026-12.md#si-pisrs-20261215t052050z) | pisrs | 67 | 0 | 0 | 0 | 31 (0) | no change `publish-lag` | — |
| [2026-12-14 05:21](checks/2026-12.md#si-pisrs-20261214t052150z) | pisrs | 67 | 0 | 0 | 0 | 31 (0) | no change `publish-lag` | — |
| [2026-12-13 05:23](checks/2026-12.md#si-pisrs-20261213t052343z) | pisrs | 67 | 0 | 0 | 0 | 31 (0) | no change `publish-lag` | — |
| [2026-12-12 05:24](checks/2026-12.md#si-pisrs-20261212t052403z) | pisrs | 67 | 0 | 0 | 0 | 31 (0) | no change `publish-lag` | — |
| [2026-12-11 05:26](checks/2026-12.md#si-pisrs-20261211t052605z) | pisrs | 67 | 0 | 0 | 0 | 31 (0) | no change `publish-lag` | — |
| [2026-12-10 00:01](checks/2026-12.md#si-pisrs-20261210t000134z) | pisrs | 67 | 0 | 0 | 0 | 31 (0) | no change `publish-lag` | — |
| [2026-12-09 15:26](checks/2026-12.md#si-pisrs-20261209t152652z) | pisrs | 68 | 0 | 0 | 0 | 31 (0) | no change `publish-lag` | — |
| [2026-12-08 05:28](checks/2026-12.md#si-pisrs-20261208t052818z) | pisrs | 67 | 0 | 0 | 0 | 31 (0) | no change `publish-lag` | — |
| [2026-12-07 05:27](checks/2026-12.md#si-pisrs-20261207t052730z) | pisrs | 67 | 0 | 0 | 0 | 31 (0) | no change `publish-lag` | — |
| [2026-12-06 05:39](checks/2026-12.md#si-pisrs-20261206t053909z) | pisrs | 67 | 0 | 0 | 0 | 31 (0) | no change `publish-lag` | — |
| [2026-12-05 05:25](checks/2026-12.md#si-pisrs-20261205t052527z) | pisrs | 68 | 0 | 0 | 0 | 30 (0) | no change `publish-lag` | — |
| [2026-12-04 05:25](checks/2026-12.md#si-pisrs-20261204t052542z) | pisrs | 68 | 0 | 0 | 0 | 30 (0) | no change `publish-lag` | — |
| [2026-12-03 05:26](checks/2026-12.md#si-pisrs-20261203t052611z) | pisrs | 74 | 0 | 0 | 0 | 30 (0) | no change `publish-lag` | — |
| [2026-12-02 05:21](checks/2026-12.md#si-pisrs-20261202t052137z) | pisrs | 151 | 0 | 0 | 0 | 30 (0) | no change `publish-lag` | — |
| [2026-12-01 05:26](checks/2026-12.md#si-pisrs-20261201t052623z) | pisrs | 90 | 7 | 1 | 0 | 29 (0) | changes found `publish-lag` | — |
| [2026-11-30 05:24](checks/2026-11.md#si-pisrs-20261130t052433z) | pisrs | 83 | 0 | 0 | 0 | 20 (0) | no change `publish-lag` | — |
| [2026-11-29 05:21](checks/2026-11.md#si-pisrs-20261129t052101z) | pisrs | 85 | 1 | 0 | 0 | 20 (0) | changes found `publish-lag` | — |
| [2026-11-28 05:25](checks/2026-11.md#si-pisrs-20261128t052558z) | pisrs | 83 | 0 | 0 | 0 | 19 (0) | no change `publish-lag` | — |
| [2026-11-27 05:24](checks/2026-11.md#si-pisrs-20261127t052456z) | pisrs | 83 | 0 | 0 | 0 | 18 (0) | no change `publish-lag` | — |
| [2026-11-26 05:23](checks/2026-11.md#si-pisrs-20261126t052333z) | pisrs | 83 | 0 | 0 | 0 | 18 (0) | no change `publish-lag` | — |
| [2026-11-25 05:20](checks/2026-11.md#si-pisrs-20261125t052053z) | pisrs | 89 | 0 | 0 | 0 | 17 (0) | no change `publish-lag` | — |
| [2026-11-24 05:44](checks/2026-11.md#si-pisrs-20261124t054419z) | pisrs | 82 | 0 | 0 | 0 | 14 (0) | no change `publish-lag` | — |
| [2026-11-23 01:46](checks/2026-11.md#si-pisrs-20261123t014603z) | pisrs | 83 | 0 | 0 | 0 | 14 (0) | no change `publish-lag` | — |
| [2026-11-23 01:42](checks/2026-11.md#si-pisrs-20261123t014214z) | pisrs | 89 | 0 | 0 | 0 | 12 (0) | no change `publish-lag` | — |

## Check it yourself

```
python tools/checktrail.py                      # the latest check of every source
python tools/checktrail.py --day 2026-11-23     # every check of a day
python tools/checktrail.py --act <id>           # when an act was seen and published
git log --grep='^Kind: check' --format='%ci %s'  # the checks in the history
```

Only the official publication has legal force; the texts here are copies for reading and searching.
