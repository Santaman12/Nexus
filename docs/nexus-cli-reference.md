# Nexus CLI — Command Reference

_Generated from the curated command tree by `scripts/ci/gen_cli_reference.py` — do not edit by hand. Every mounted REST endpoint is additionally reachable via `nexus api <tag> <op>`._

## auth

- `nexus auth login --url --key` — Verify the key against the server and persist it for future calls.
- `nexus auth logout` — Forget the saved credentials.
- `nexus auth status --url --key` — Report whether the configured (or given) target is reachable.

## board

- `nexus board achievements` — Show unlocked + locked achievements.
- `nexus board bio` — Show the AI-generated bio.
- `nexus board bio-regenerate --yes --dry-run` — Regenerate the AI bio.
- `nexus board heatmap --days` — Show the activity heatmap cells.
- `nexus board profile` — Show the profile (meta + people + review count).
- `nexus board records` — Show personal records.
- `nexus board summary --window-days` — Show personal totals + streaks over a window.

## brain

- `nexus brain deep-model <model> --persist --yes --dry-run` — Set the mission worker's deep model.
- `nexus brain list` — List configured brain providers (alias of status).
- `nexus brain status` — Show configured providers and which one is active.
- `nexus brain subagent-switch <provider> --persist --yes --dry-run` — Switch the mission-worker provider (e.g. Codex -> OpenAI).
- `nexus brain switch <provider> --persist --yes --dry-run` — Switch the ACTIVE main brain provider (e.g. `nexus brain switch openai`).
- `nexus brain test <provider> --dry-run` — Test connectivity + auth for a provider.

## clis

- `nexus clis check <name> --yes --dry-run` — Probe a CLI's binary + auth (refreshes its status).
- `nexus clis connect <name> --json-body --yes --dry-run` — Connect a CLI's auth (oauth_cli flow or api_key).
- `nexus clis disconnect <name> --yes --dry-run` — Remove a CLI's stored auth credentials.
- `nexus clis install <name> --method --yes --dry-run` — Start an install job for a CLI (output streams in the desktop view).
- `nexus clis list` — List all CLIs with status (connected, installed, version, 7-day usage).
- `nexus clis show <name>` — Show one CLI (homepage, install methods, auth mode, secrets set).
- `nexus clis usage <name>` — Show a CLI's recent usage history.
- `nexus clis usage-stats <name>` — Show a CLI's aggregated usage stats (success rate, avg duration, top commands).

## commands

- `nexus commands list` — List every registry command (id, endpoint, params, danger, UI section).
- `nexus commands show <command_id>` — Show one command's full definition (params schema, voice aliases).

## computer-use

- `nexus computer-use cancel <mission_id> --yes --dry-run` — Cancel one active run.
- `nexus computer-use cancel-all --yes --dry-run` — Cancel every active run (queued and running).
- `nexus computer-use list --limit` — List active and recent Computer-Use runs.
- `nexus computer-use show <mission_id>` — Show one run: status, goal, exit code, final output.
- `nexus computer-use start <goal> --timeout-s --yes --dry-run` — Start a desktop goal in the background; prints the mission id.

## conductor

- `nexus conductor add --def --yes --dry-run` — Add a job from a Job JSON document.
- `nexus conductor delete <job_id> --yes --dry-run` — Delete a job.
- `nexus conductor list` — List Conductor jobs + a run summary.
- `nexus conductor run <job_id> --yes --dry-run` — Manually trigger a job run.
- `nexus conductor show <job_id>` — Show one job + recent runs.
- `nexus conductor toggle <job_id> --enabled --yes --dry-run` — Enable or disable a job.

## config

- `nexus config get <path>` — Get a config value by dotted path (control-key gated).
- `nexus config language get` — Show the current reply language + the available options.
- `nexus config language set <lang> --persist --yes --dry-run` — Set the reply language (hot-reloads, no restart).
- `nexus config list` — List the mutable-settings allowlist (path, risk tier, restart needed).
- `nexus config set <path> <value> --reason --yes --dry-run` — Set a mutable config value via the atomic write pipeline (destructive: --yes).

## contacts

- `nexus contacts add --name --alias --relationship --email --phone --url --tag --organization --role --birthday --note --favorite --json-body --yes --dry-run` — Add a contact (field flags, or --json-body for the full record).
- `nexus contacts delete <slug> --yes --dry-run` — Delete a contact.
- `nexus contacts edit <slug> --name --alias --relationship --email --phone --url --tag --organization --role --birthday --note --favorite --json-body --yes --dry-run` — Edit a contact — only the given flags change (partial PATCH).
- `nexus contacts export --out` — Export all contacts as vCard 3.0 (.vcf).
- `nexus contacts import <file> --yes --dry-run` — Import contacts from a vCard file (merges, never clobbers).
- `nexus contacts list` — List contacts.
- `nexus contacts show <slug>` — Show one contact.

## costs

- `nexus costs entries --days --provider --model --role --surface --search --sort --limit --offset` — The individual model calls behind the totals.
- `nexus costs rates --days` — The rate card per model — and which models have no published rate.
- `nexus costs summary --days --provider --model --role --surface --search` — Totals plus the breakdown by provider, model, role, surface and day.

## docs

- `nexus docs list` — List documentation pages.
- `nexus docs search <query>` — Search the docs.
- `nexus docs show <slug>` — Show one doc page's body.
- `nexus docs tree` — Show the Diataxis-grouped doc tree.

## friends

- `nexus friends add --json-body --yes --dry-run` — Add a friend.
- `nexus friends delete <friend_id> --yes --dry-run` — Delete a friend and their channels.
- `nexus friends edit <friend_id> --json-body --yes --dry-run` — Edit a friend (partial).
- `nexus friends list` — List friends with their channels.
- `nexus friends message <friend_id> --text --yes --dry-run` — Send an outbound message to a friend (consequential — needs --yes).
- `nexus friends messages <friend_id>` — Show the message thread with a friend.
- `nexus friends show <friend_id>` — Show one friend (detail + channels + permission profile).

## frontier

- `nexus frontier ack --yes --dry-run` — Acknowledge (dismiss) the pending frontier proposals.
- `nexus frontier pending` — List proposed model upgrades awaiting acknowledgement.

## ide

- `nexus ide archive-terminal <name> --restore --workspace --dry-run` — Hide a coding session from the chat list, or restore it.
- `nexus ide close-terminals <names> --yes --dry-run` — Stop several coding agents and close their terminal panes.
- `nexus ide move-terminal <name> <target_workspace> --workspace --beside --side --dry-run` — Move a terminal pane into another open workspace.
- `nexus ide rename-terminal <name> <new_name> --dry-run` — Rename a running terminal pane without restarting its agent.

## local-models

- `nexus local-models assistant benchmarks --refresh --provider` — Read the benchmark data used by the assistant.
- `nexus local-models assistant diagnose --provider` — Start a guided diagnostic conversation.
- `nexus local-models assistant health --provider` — Read the selected provider's local-model health.
- `nexus local-models assistant session --provider` — Read the existing assistant session and its readiness.
- `nexus local-models assistant setup --provider` — Start the existing guided setup conversation.
- `nexus local-models assistant test --role --provider` — Run the setup test for all roles or the selected roles.
- `nexus local-models catalog recommended --provider` — The curated shortlist ranked for this machine, with its review date.
- `nexus local-models catalog search <query> --sort --capability --limit --provider` — Browse the library; offline is reported as a sentence, not a failure.
- `nexus local-models catalog tags <name> --provider` — Every tag of one library model with size, quantization, context and fit.
- `nexus local-models hf enable <state> --provider --dry-run` — Show or flip the Hugging Face browsing switch.
- `nexus local-models hf files <user> <repo> --provider` — The .gguf files of one repository with quantization, size and fit.
- `nexus local-models hf pull <user> <repo> --quant --provider --dry-run` — Start pulling hf.co/<user>/<repo>[:<quant>] through the normal pull path.
- `nexus local-models hf search <query> --sort --limit --provider` — GGUF repositories on Hugging Face.
- `nexus local-models models delete <name> --reassign --provider --yes --dry-run` — Remove a download from the server (refused while a role still uses it).
- `nexus local-models models list --provider` — Every download with its facts, what is loaded, and the disk total.
- `nexus local-models models show <name> --provider` — One download with the long facts (license, parameters, template).
- `nexus local-models models unload <name> --provider --yes --dry-run` — Free the memory a loaded model holds; the next turn pays the load again.
- `nexus local-models options clear <name> --provider --dry-run` — Drop the profile so the server's defaults apply again.
- `nexus local-models options get <name> --provider` — The profile of one model as configured (empty when none).
- `nexus local-models options set <name> <values> --provider --dry-run` — Replace the profile of a model with the given knobs (whole set).
- `nexus local-models options suggest <name> --provider` — An advisory profile for this machine, with one reason per knob.
- `nexus local-models roles list --provider` — Every role with its pick, what qualifies, and the recommendation.
- `nexus local-models roles set <role> <model> --provider --dry-run` — Assign a model to a role (written through the config writers).
- `nexus local-models server autostart <state> --provider --dry-run` — Show or flip "start the server with Nexus" (fires only while local models are in use).
- `nexus local-models server env-guide --os --provider` — Copyable per-OS commands for the server's environment variables.
- `nexus local-models server log --lines --provider` — The last lines of the server log Nexus writes when it starts the server.
- `nexus local-models server status --provider` — Runtime picture plus what is loaded and how much disk the downloads take.
- `nexus local-models server stop --provider --yes --dry-run` — Stop the server Nexus itself started (never one started elsewhere).
- `nexus local-models server test <base_url> --provider` — Probe a host before saving it: version and latency, or why it failed.
- `nexus local-models server verify --provider` — Prove the setup works: the server, one real chat answer, one real embedding.

## marketplace

- `nexus marketplace browse` — Show everything the community marketplace offers, and what you already have.
- `nexus marketplace connect-pat <plugin_id> --token --yes --dry-run` — Connect a plugin with a personal access token.
- `nexus marketplace connect-poll <plugin_id> <flow_id>` — Poll an in-progress OAuth connect flow.
- `nexus marketplace connect-start <plugin_id> --yes --dry-run` — Begin an OAuth connect flow (prints the redirect URI + flow id).
- `nexus marketplace disconnect <plugin_id> --yes --dry-run` — Disconnect a plugin.
- `nexus marketplace install <item_id> --yes --dry-run` — Install a marketplace entry by name — skill or plugin — and report it.
- `nexus marketplace list` — List marketplace plugins + their connection status.

## mcps

- `nexus mcps check <name> --yes --dry-run` — Health-check an MCP server (lists its tools).
- `nexus mcps delete <name> --yes --dry-run` — Remove an MCP server.
- `nexus mcps disable <name> --yes --dry-run` — Disable an MCP server.
- `nexus mcps enable <name> --yes --dry-run` — Enable an MCP server.
- `nexus mcps import-claude-desktop --yes --dry-run` — Import MCP servers from the Claude Desktop config.
- `nexus mcps list` — List MCP servers + a summary.

## missions

- `nexus missions approve-tool <mission_id> <trace_id> --yes --dry-run` — Approve one paused mission tool call and resume it.
- `nexus missions cancel <mission_id> --yes --dry-run` — Cancel a running mission (kills its worker).
- `nexus missions deny-tool <mission_id> <trace_id> --reason --dry-run` — Deny one paused mission tool call without executing it.
- `nexus missions dispatch <prompt> --language --confirmed --yes --dry-run` — Dispatch a new self-healing mission — spawns a worker (destructive: --yes).
- `nexus missions kill <worker_id> --yes --dry-run` — Hard-kill a worker process by id.
- `nexus missions list --state --limit` — List missions (optionally filtered by state).
- `nexus missions rerun <mission_id> --confirmed --yes --dry-run` — Re-dispatch a terminal mission's prompt as a new linked mission.
- `nexus missions result <mission_id>` — Read a mission's signed outcome and actual deliverable contents.
- `nexus missions show <mission_id>` — Show one mission with its events + verdicts.
- `nexus missions tool-approvals <mission_id>` — List supervisor tool calls waiting for approval in a mission.

## outputs

- `nexus outputs files <slug>` — List the artifacts a mission produced.
- `nexus outputs graph <slug>` — Print a session's mission-map page (self-contained HTML node graph).
- `nexus outputs list` — List output sessions (a mission's deliverable folders).
- `nexus outputs open-with <slug> <path> --opener --yes --dry-run` — Open an artifact with a chosen editor (desktop only).
- `nexus outputs openers` — List installed editors/apps that can open an artifact.
- `nexus outputs plan <slug>` — Show a session's plan + steps.
- `nexus outputs preferred-opener <opener> --yes --dry-run` — Get or set the default artifact opener.

## permissions

- `nexus permissions open-settings <permission_id> --yes --dry-run` — Open the matching macOS privacy pane through LaunchServices.
- `nexus permissions request <permission_id> --yes --dry-run` — Ask macOS for one permission through the same service the app uses.
- `nexus permissions reset <permission_id> --bundle-id --yes --dry-run` — Forget what macOS recorded for Personal Nexus, so it asks again on next use (macOS only).
- `nexus permissions status --include-automation` — Show each macOS privacy permission and what is waiting on one. Never prompts.

## refresh

- `nexus refresh` — Clear the cached API schema (next call re-fetches it).

## sessions

- `nexus sessions command <session_id> <command> --arguments --request-id --yes --dry-run` — Run an explicit command in a Nexus or agent chat.
- `nexus sessions control <session_id>` — Read a chat's current work mode and persistent goal.
- `nexus sessions delete <session_id> --yes --dry-run` — Delete a text conversation thread.
- `nexus sessions latest-turn --session-id` — Show the latest persisted user transcript and its complete turn.
- `nexus sessions list --days --limit` — List text + voice sessions, newest first.
- `nexus sessions resume <kind> <session_id> --yes --dry-run` — Seed the brain from a past conversation to continue it in text.
- `nexus sessions show <kind> <session_id>` — Show one conversation with its messages.
- `nexus sessions speak <kind> <session_id> --yes --dry-run` — Start a voice session seeded from a past conversation (503 on headless).

## skills

- `nexus skills catalog-install <name> --source-url --title --raw-url --yes --dry-run` — Install a skill from the catalog (lands as a draft).
- `nexus skills catalog-search <query>` — Search the installable skill catalog.
- `nexus skills commit --draft --yes --dry-run` — Commit a generated draft to disk (still state=draft until enabled).
- `nexus skills create <intent> --name --trigger --schedule --language --yes --dry-run` — Author AND write a new skill in one step (the voice path's `create-skill`).
- `nexus skills disable <name> --yes --dry-run` — Deactivate a skill.
- `nexus skills draft <intent> --name-hint --category --trigger --schedule --language --yes --dry-run` — Generate a skill draft from an intent WITHOUT writing it (review, then `commit`).
- `nexus skills enable <name> --yes --dry-run` — Activate a skill.
- `nexus skills import <source> --yes --dry-run` — Install a skill from a local folder or a SKILL.md link.
- `nexus skills list` — List all discovered skills.
- `nexus skills reload --yes --dry-run` — Re-scan the skills directory.
- `nexus skills show <name>` — Show one skill's detail.

## socials

- `nexus socials add --json-body --yes --dry-run` — Add a social link.
- `nexus socials delete <social_id> --yes --dry-run` — Delete a social link.
- `nexus socials edit <social_id> --json-body --yes --dry-run` — Edit a social link (partial).
- `nexus socials list` — List social links.

## system

- `nexus system audio-devices --output --input` — List audio devices, or pick where the voice plays / which mic listens.
- `nexus system restart --force --yes --dry-run` — Refuse a CLI restart; use the desktop UI's explicit Restart action.
- `nexus system status` — Report server reachability + version (GET /api/control/auth/probe).

## tasks

- `nexus tasks cancel <task_id> --yes --dry-run` — Soft-cancel a scheduled/running task.
- `nexus tasks create --json-body --yes --dry-run` — Create + schedule a task from a TaskSpec JSON document.
- `nexus tasks delete <task_id> --yes --dry-run` — Hard-delete a task (terminal states only, server-enforced).
- `nexus tasks get <task_id>` — Show one task with its step timeline.
- `nexus tasks list --state --limit` — List tasks (optionally filtered by state).

## telephony

- `nexus telephony config` — Show the telephony config.
- `nexus telephony outbound <to> --message --yes --dry-run` — Place a real outbound call (destructive: costs money; needs --yes).
- `nexus telephony status` — Report telephony availability/status.

## version

- `nexus version` — Print the nexusctl version.

## wiki

- `nexus wiki backfill --days --max-sessions --preview --yes --dry-run` — Backfill recent Realtime sessions through evidence-safe Wiki capture.
- `nexus wiki health` — Show wiki subsystem health: bootstrap, last write, chain failures, backlog (spec A5).
- `nexus wiki ingest <text> --source --dry-run` — Store a fact through the guarded Wiki curator.
- `nexus wiki page <slug>` — Read a wiki page by vault path / slug.
- `nexus wiki recall <query>` — Full-text search the wiki.
- `nexus wiki reindex --preview` — Rebuild the wiki search index from the active vault.
- `nexus wiki tree` — Show the vault folder tree + stats.
- `nexus wiki vaults` — List the user's registered Obsidian vaults (connect picker, spec A6).

## workflows

- `nexus workflows create --def --yes --dry-run` — Create a workflow from a WorkflowDef JSON document.
- `nexus workflows delete <workflow_id> --yes --dry-run` — Delete a workflow.
- `nexus workflows list` — List workflows + a run summary.
- `nexus workflows run <workflow_id> --yes --dry-run` — Trigger a workflow run.
- `nexus workflows run-history --workflow-id` — List workflow runs (optionally for one workflow).
- `nexus workflows show <workflow_id>` — Show one workflow + recent runs.

