# nexusctl — Nexus Control CLI

`nexusctl` drives a **running** Personal Nexus instance from the terminal,
the way `gcloud` drives Google Cloud. It is a thin HTTP client over the REST
API and works on Windows, macOS, and Linux.

## Install
It ships with Nexus. Activate the console script once:
```bash
pip install -e . --no-deps
nexusctl version
```

## Connect
- **Desktop (same machine):** zero config — defaults to `http://127.0.0.1:47821`
  and reads the local control key automatically.
- **Remote VPS:** `nexusctl auth login --url https://host:port --key jctl_…`
  (the key is the one from the server's Control API; on a VPS the key is the
  security boundary). Or set `NEXUSCTL_BASE_URL` / `NEXUSCTL_CONTROL_KEY`.

## Core commands
```bash
nexusctl system status                 # is the server reachable?
nexusctl system restart                # deterministic app restart
nexusctl tasks list --state scheduled
nexusctl tasks get <id>
nexusctl tasks create --json-body '{"title":"remind",
  "trigger":{"type":"after_delay","delay_seconds":60},
  "action":{"kind":"speak","text":"stand up"}}'
nexusctl tasks cancel <id>
```

## Every endpoint (auto-layer)
`nexusctl api <tag> <operation>` exposes **every** server endpoint, generated
live from the OpenAPI schema — new server features appear here automatically.
```bash
nexusctl api --help
nexusctl refresh        # force re-read the schema
```

## Output
Add `--json` before any command for machine-readable output:
`nexusctl --json tasks list`.

## Shell completion
`nexusctl --install-completion` (bash/zsh/fish/PowerShell).

## Known boundary
Against a remote VPS, v1 reliably drives the Bearer-gated `/api/control/*`
surface; same-origin UI routes (`/api/tasks/*`, `/api/settings/*`) are intended
for loopback — reach them remotely via an SSH tunnel until they are key-gated
server-side.
