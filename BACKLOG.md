# Development queue

| ID | State | Acceptance criteria |
|---|---|---|
| LAB-01 | Complete, synthetic | Suppress ACK after commit, reopen stores, retry same ID and observe one row and zero pending. |
| LAB-02 | Complete, synthetic | Interrupt a child process after receiver commit, restart from persisted sender data without supplying the payload again and assert one delivery. |
| LAB-03 | Ready | Model a bounded outage with a fixed seed and compare queued, confirmed and duplicate counts across two retry schedules. |
| DEMO-01 | Waiting for build | Capture Gate A observations according to [evidence rules](EVIDENCE.md). |
| VERIFY-01 | Waiting for demo | Review every revision 2 case R1–R12 against the same candidate build. |

Take one ready item per change. Add a regression test and update project state together. Keep the public state limited to sanitized summaries. A new build requires a fresh evidence review.
