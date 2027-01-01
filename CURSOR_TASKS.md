# SpaceV — Cursor daily work orders

**Updated:** 2027-01-01 (Europe/Vilnius)  
**Status:** ACTIVE — review the existing private implementation; external verification is not evidenced in shared records.  
**Architecture:** revision 2. Research baseline: `3aaab6023141bf6f6f79fa00ea9bb56944d9e290`.

This is the single daily task queue maintained by the research coordinator. Read it at the start of each work session from the latest `main`, then work from the active item below. This public file is a sanitized handoff; the owner supplies the private rev 2 specification and first-demo checklist locally. Do not copy private sources into this repository.

**Open this queue from any workspace:** Read [the public file on GitHub](https://github.com/Kausiukas/SpaceV/blob/main/CURSOR_TASKS.md) directly. If using Git, verify that `origin` is `Kausiukas/SpaceV` in a **separate public lab checkout** before using fetch/show to read `main:CURSOR_TASKS.md`. Use the owner-designated private implementation checkout only for DEMO-01; do not change its remotes or fetch the public queue into it.

## Current sprint — DEMO-01 / review and rehearse the existing implementation (READY FOR INVENTORY)

**Workspace boundary:** This public Python checkout is the synthetic lab only (LAB-01–06). Do not build, copy or port the transport here. Use the existing owner-designated private implementation workspace for DEMO-01. If you cannot identify that workspace, stop and ask the owner; do not create a replacement. Keep the two checkouts separate; do not move, overwrite or publish either tree.

1. In the private workspace, record the current revision, working-tree status, available peer/relay entry points, existing tests and repeatable run commands. Preserve existing work. Run the existing private baseline; the Python lab commands are optional synthetic checks, not a transport baseline.
2. Read the owner-supplied rev 2 specification and first-demo checklist locally. Confirm filenames, revision and the R5 fault boundary. If the documents are missing, continue inventory only; do not infer requirements or change protocol behavior.
3. Map existing implementation and tests to R1–R12, marking each as covered, partial, missing or not run with an evidence reference. Reuse working components. Close only the smallest evidenced local DEMO-01/R5 gaps; do not start a parallel build, port a synthetic timer or broaden scope.
4. Rehearse normal local delivery in both directions. In a separate R5 case, interrupt after the receiver durably records the synthetic message but before sender ACK receipt. Reconnect, retry the same ID, observe final sender confirmation and verify exactly one durable receiver inbox row. If the interruption point is not observed, mark INCONCLUSIVE. This is local integration, not external Gate A.

### Acceptance and hand-back

- Record the actual tested commit, commands and environment. For each node separately, report upstream internet provider/access and how it was verified, local Ethernet/Wi-Fi link, and relay placement. Mark unknowns explicitly; a wired local link alone does not establish a non-satellite uplink.
- Record baseline test count/status and each candidate check as NOT RUN / PASS / FAIL / INCONCLUSIVE.
- For R5 record case/message ID, durable commit evidence, confirmed ACK suppression point, same-ID retry, final sender confirmation and receiver row count. Keep raw and redacted operational logs in private storage; commit only sanitized, non-sensitive summaries.
- Return privately the public work-order revision read from `main` and the distinct private implementation commit actually tested, plus the implementation summary, reproduction commands, evidence status and highest-value blocker. Keep the private commit out of this public file. Stop for review; no push, merge, or external deployment unless separately authorized.

## Next tasks (not assigned yet)

| Order | Task | State / dependency |
|---|---|---|
| 1 | Review local candidate against rev 2 and the demo checklist | Waiting for the active task hand-back |
| 2 | DEMO-01 external Gate A: ordinary-internet evidence, verified non-satellite uplinks for both peers | Waiting for reviewed candidate and owner-approved test topology |
| 3 | VERIFY-01: all R1–R12 cases on the same candidate build | Waiting for Gate A evidence |
| 4 | Starlink Mini comparison, operational hardening and separate consensus research | Later scope; not authorized here |
| 5 | Terrestrial cellular bearer continuity and owner-controlled eSIM/numbering dependencies | Parallel research only; no Cursor implementation assignment. Lawful network, number and interconnect rights remain open. |

## Daily coordination rules

- Read [BACKLOG.md](BACKLOG.md), [PROJECT_STATE.json](PROJECT_STATE.json) and [EVIDENCE.md](EVIDENCE.md) before acting. Reconcile this queue with current local work; if the same task is underway or done, do not restart it. Return new evidence and wait for prioritization.
- Use only the active ready task; do not broaden scope. Keep existing uncommitted changes. No credentials, private research, device identifiers, network addresses or raw operational logs in commits, issues or CI.
- Preserve the distinction between synthetic lab output, local integration, external Gate A and verified Gate B. Gate B requires evidence for all 12 cases. No Starlink settings, operator access, cloud deployment, blockchain integration or purchases during this slice.
- The coordinator refreshes this file daily based on verified evidence. A new date alone is not a new task, and a test proposal is not a passed result.

## Latest research check

- LAB-06 merged on 2026-12-17; offline lab results remain synthetic.
- Checked 2027-01-01: main offline CI passed; no private implementation hand-back or external test evidence appeared in shared records. Retain the active inventory and local R5 rehearsal task; private progress remains unknown. The external baseline still needs verified non-satellite upstream access for each peer. A terrestrial cellular IP uplink needs its own upstream proof; local Wi-Fi/Ethernet or handset state alone is insufficient. Parallel cellular research is proposal-only.
- External Gate A remains NOT RUN in shared records; Gate B remains 0/12 verified.
- Pending LAB-07 adaptive-timer experiment is a research proposal, not part of this implementation.
