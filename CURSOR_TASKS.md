# SpaceV — Cursor daily work orders

**Updated:** 2026-12-18 (Europe/Vilnius)  
**Status:** ACTIVE — local implementation handoff; external verification is not evidenced in shared records.  
**Architecture:** revision 2. Research baseline: `3aaab6023141bf6f6f79fa00ea9bb56944d9e290`.

This is the single daily task queue maintained by the research coordinator. Read it at the start of each work session from the latest `main`, then work from the active item below. This public file is a sanitized handoff; the owner supplies the private rev 2 specification and first-demo checklist locally. Do not copy private sources into this repository.

## Current sprint — DEMO-01 / local candidate (READY)

**Goal:** Build one minimal reproducible local two-peer/one-relay candidate for the approved v0 transport. Six offline synthetic lab tasks are complete; the real transport and external baseline are not established in the current shared evidence. Do not redo LAB-01–06.

1. Open the existing SpaceV checkout. Record current branch, HEAD, working tree and Python version. Preserve existing local edits. Fetch the latest `main`; read this file from it without resetting existing work. Create a separate local development branch when appropriate.
2. Run the existing baseline from the repository root with Python 3.11+: `python -m unittest discover -v` and `python -m spacev`. Return actual exit status and test count; stop and report if a regression prevents progress.
3. Read the owner-supplied local rev 2 specification and first-demo checklist. Confirm filename, revision, and that R5 interrupts after durable receiver commit but before the sender obtains its ACK. If unavailable, request the files; continue only independent baseline work meanwhile.
4. Implement a minimal local candidate with two independent peer processes/stores and one opaque relay using rev 2. Use existing maintained TLS and storage libraries and the specified trust/HELLO, durable message/ACK and reconnect rules. Do not port the synthetic LAB-06 oracle timer or invent a new production timer. Provide repeatable start and stop commands. No broad refactors.
5. Demonstrate ordinary local delivery in both directions. Separately rehearse R5: after the receiver durably commits a synthetic message, suppress ACK before sender receipt; reconnect, retry the same ID, receive confirmation, and verify exactly one durable receiver inbox row. If the interruption point cannot be established, mark INCONCLUSIVE. Distinguish the local rehearsal from external Gate A.

### Acceptance and hand-back

- Record the actual tested commit, commands, environment and local topology.
- Record baseline test count/status and each candidate check as NOT RUN / PASS / FAIL / INCONCLUSIVE.
- For R5 record case/message ID, durable commit evidence, confirmed ACK suppression point, same-ID retry, final sender confirmation and receiver row count. Keep raw and redacted operational logs in private storage; commit only sanitized, non-sensitive summaries.
- Return the implementation summary, local commit, reproduction commands, evidence status and highest-value blocker to the owner. Stop for review; no push, merge, or external deployment unless separately authorized.

## Next tasks (not assigned yet)

| Order | Task | State / dependency |
|---|---|---|
| 1 | Review local candidate against rev 2 and the demo checklist | Waiting for the active task hand-back |
| 2 | DEMO-01 external Gate A: ordinary-internet evidence, verified non-satellite uplinks for both peers | Waiting for reviewed candidate and owner-approved test topology |
| 3 | VERIFY-01: all R1–R12 cases on the same candidate build | Waiting for Gate A evidence |
| 4 | Starlink Mini comparison, operational hardening and separate consensus research | Later scope; not authorized here |

## Daily coordination rules

- Read [BACKLOG.md](BACKLOG.md), [PROJECT_STATE.json](PROJECT_STATE.json) and [EVIDENCE.md](EVIDENCE.md) before acting. Reconcile this queue with current local work; if the same task is underway or done, do not restart it. Return new evidence and wait for prioritization.
- Use only the active ready task; do not broaden scope. Keep existing uncommitted changes. No credentials, private research, device identifiers, network addresses or raw operational logs in commits, issues or CI.
- Preserve the distinction between synthetic lab output, local integration, external Gate A and verified Gate B. Gate B requires evidence for all 12 cases. No Starlink settings, operator access, cloud deployment, blockchain integration or purchases during this slice.
- The coordinator refreshes this file daily based on verified evidence. A new date alone is not a new task, and a test proposal is not a passed result.

## Latest research check

- LAB-06 merged on 2026-12-17; offline lab results remain synthetic.
- Checked 2026-12-18: main offline CI passed; no Cursor hand-back was visible in the shared records checked. Retain the active local candidate task. This does not establish whether private local work has started.
- External Gate A remains NOT RUN in shared records; Gate B remains 0/12 verified.
- Pending LAB-07 adaptive-timer experiment is a research proposal, not part of this implementation.
