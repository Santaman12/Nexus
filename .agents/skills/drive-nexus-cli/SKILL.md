---
name: drive-nexus-cli
description: >-
  Use when you (a Claude Code / Codex session, or any terminal agent) need to
  control a running Personal Nexus instance — switch the brain provider, dispatch
  or inspect missions, read/write config, search the wiki, manage skills, browse
  outputs, etc. Teaches the `nexus` CLI: zero-config local auth, machine-readable
  output, and the safety flags. Trigger phrases: "control Nexus", "drive Nexus
  from the CLI", "switch Nexus's brain provider", "dispatch a Nexus mission".
---

# Drive Nexus from the CLI

Nexus exposes its entire WebUI action surface as a command-line tool, the same
way `gcloud` / `aws` exposes a cloud platform. You drive a **running** Nexus over
HTTP — no need to be inside the app.

## Setup (one time)

The CLI ships with the package, so after `pip install -e .` the `nexus` binary is
on PATH (aliases: `nexusctl`, `jctl`). Check it:

```bash
nexus version
```

**Auth is zero-config on the same machine as a running Nexus.** The desktop app
writes its live port + control token to a single-instance session file; the CLI
discovers it automatically, and falls back to the machine's control key. You do
not need to log in. Confirm reachability:

```bash
nexus system status        # {"reachable": true} when Nexus is running
```

For a **remote** Nexus (e.g. a VPS), tunnel it to loopback and point the CLI at it:

```bash
ssh -L 47821:127.0.0.1:47821 <host>          # then it behaves like local
# or, explicitly, per call:
nexus --url http://127.0.0.1:47821 --key "$JCTL" missions list
```

## How to use it (agent ergonomics)

- **Discover commands**: `nexus --help`, `nexus <group> --help`. Every mounted
  REST endpoint is also reachable generically via `nexus api <tag> <op> --help`.
- **Machine-readable output**: put `--json` *before* the group, e.g.
  `nexus --json missions list`. Parse that, not the human table.
- **Preview before acting**: `--dry-run` on any command prints the exact request
  (method, path, body, whether auth is attached) and sends nothing.
- **Authorize destructive actions**: reversible actions (switch provider, set
  language, enable a skill) just run. Destructive ones (any `DELETE`, `config
  set`, `missions dispatch`, `telephony outbound`) refuse unless you pass `--yes`
  (or set `NEXUS_CLI_ASSUME_YES=1`). This is deliberate — only add `--yes` when
  you mean it.
- **Never** pass a secret as an inline argument; `auth login` and PAT connects
  read it from a hidden prompt or stdin (`--key -`).

## Common tasks

```bash
# Switch the active brain provider (the flagship; reversible)
nexus brain switch openai
nexus brain subagent-switch openai          # switch the worker/sub-agent provider
nexus --json brain status                   # which provider is active

# Config (atomic write pipeline; `set` is destructive)
nexus --json config get brain.primary
nexus config set ui.theme dark --yes
nexus config language set en

# Missions (dispatch is destructive — spawns a worker)
nexus --json missions list --state RUNNING
nexus missions dispatch "summarize today's PRs" --yes
nexus --json missions show <id>

# Knowledge + history + outputs
nexus --json wiki recall "insurance policy"
nexus --json sessions list
nexus --json outputs list

# Skills, board, workflows, mcps, docs, … (every domain has a group)
nexus --json skills list
nexus --json board summary
nexus api --help                            # the full auto-generated surface
```

## Rules

- Read with `--json` and parse; act with explicit intent.
- `--dry-run` first when unsure what a destructive command will send.
- If `nexus system status` reports unreachable, Nexus is not running — start it
  (`nexus serve` for headless) rather than retrying blindly.
