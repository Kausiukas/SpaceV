# SpaceV

SpaceV investigates reliable, authenticated messaging across intermittent internet connections. The first target is two peers with separate durable stores and an opaque relay. Establish an ordinary internet baseline before comparing satellite access.

## Lab

Run from the repository root with Python 3.11 or newer. No packages, credentials or network access required.

```sh
python -m unittest discover -v
python -m spacev
```

The offline experiment models a lost acknowledgement after a receiver commits a message. It uses SQLite, reopens both stores between attempts and prints synthetic observations as JSON. It does not implement transport, authentication or satellite integration.

See [project state](PROJECT_STATE.json), [backlog](BACKLOG.md) and [evidence rules](EVIDENCE.md). This repository is public. Keep private research, credentials, device identifiers, network addresses and raw operational logs out of commits, issues and CI.
