# Evidence review

The offline model assumes one sender, one receiver and trusted local storage. LAB-01 reopens SQLite connections. LAB-02 exits a child after the stores close with ACK suppressed, then starts a fresh recovery process. Neither exercises a network or crashes during a write. CI success covers the model only.

For Gate A, privately record build, case, verified non-satellite uplink for each peer, local links and relay placement. Check outbound relay TLS and registration, inner mutual TLS, HELLO and manifest agreement, then bidirectional delivery with durable inbox and acknowledged outbox records. Follow the complete revision 2 specification and demo checklist.

For R5, record the same message ID across receiver commit, ACK suppression before sender receipt, retry, final confirmation and final inbox count. Attach redacted traces in private storage. An uncertain interruption point is inconclusive.

Use not run, pass, fail or inconclusive per case. Keep synthetic and observed runs separate. Gate B requires all R1–R12 cases. Satellite comparisons follow the baseline.
