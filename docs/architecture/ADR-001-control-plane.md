# ADR-001: One logical control plane for Victorious Framework
Status: proposed for merge; runtime integrations are not established by this ADR.
Date: 2026-11-29. Attribution: Victorious / Victorious Framework.

## Decision
Reuse the existing fleet, rather than introduce Hermes/Grok Bot or a second coordinator. Keep every app independently usable. This repository holds the architecture registry, not private runtime state. The registry is normative for role ownership, not proof that a capability is implemented or tested.

| Responsibility | Authority |
|---|---|
| Distributed job assignment, leases, retries, outcomes | VictorLinux existing fleet coordinator |
| Android execution, permission, root grants, audit | DroidCommand AI on the target device |
| Bot profiles, conversations and team turns | VictorBots |
| Messaging and final send consent | VictorSMS |
| File operations and user-scoped file access | File-Manager |
| Terminal operations | VictorSuite |
| Private connectivity / desktop control | Victorious Mesh / RustDeskV respectively |
| APK metadata and signing trust | fleet-manifest |

Sources: [coordinator contract](https://github.com/Victorious93/VictorLinux/blob/main/fleet/docs/FLEET.md), [Android worker](https://github.com/Victorious93/droidcommand-AI/blob/main/docs/FLEET_WORKER.md), [VictorBots](https://github.com/Victorious93/VictorBots), [VictorSMS](https://github.com/Victorious93/victorsms), [File-Manager](https://github.com/Victorious93/File-Manager), [release feed](https://github.com/Victorious93/fleet-manifest). Documentation is not evidence of live-device operation.

## Integration constraints
- One active coordinator per enrolled fleet. A phone never becomes a competing scheduler. A VPS may host an explicitly migrated coordinator, not an uncoordinated replica. Existing local Android use is independent.
- Reuse fleet protocol v1 and its golden fixtures. Its authenticated long-poll transport is not AI polling; triggers are events, user requests or deterministic timers. Never spend model tokens on idle checks.
- VictorBots submits work through an authenticated, owner-authorized adapter to the existing coordinator; a bot's text cannot authorize work. This adapter is a follow-up, not claimed present. VictorBots standalone chat and routines remain intact.
- VictorSMS owns final send consent; File-Manager owns user-scoped file grants. A coordinator cannot grant either. Keep message recipients, folder grants and secrets private.
- Keep local inference first, deterministic scripts before inference when suitable, cloud only under explicit policy and budget. Do not silently switch providers. Model routing must consider tool support, latency, memory, and cost rather than price alone.
- Every job carries a correlation identity, an explicit project, allowed operation and bounded inputs. Preserve existing protocol ids, attempt fencing and deduplication. Do not automatically retry uncertain external side effects.
- Shared project knowledge is a planned logical service hosted by VictorLinux, distinct from local conversation stores; do not copy all chats or private files into it. Explicit project membership, provenance, retention, revocation and backup are required.
- A shared skills catalog is planned in this repo: manifests declare version, inputs, required capabilities and risk; they never grant permission or execute code on import.
- GitHub CI runs and verified artifacts are evidence. No automatic production deploy or merge without required checks passing. Public registry never contains credentials, personal data, internal addresses or runtime logs.

## Delivery order and gates
1. Establish central role registry and CI validation (this PR). No submodule or runtime changes.
2. Reconcile actual coordinator/worker protocol and integration tests; run a real 2-node test, then 3–4 phones. Verify offline, revoked, cancelled and uncertain jobs.
3. Implement an authenticated owner/client submission boundary on the existing coordinator; use idempotent submissions, read-only status and scoped cancellation. Test cross-project isolation, replay, crash recovery and explicit approvals.
4. Connect VictorBots and DroidCommand planning/Forge through that boundary; preserve standalone behavior and local permission checks. Add project-scoped knowledge and artifact references with opt-in access.
5. Add versioned skill catalog and deterministic/local/cloud routing with explicit policy. Integrate existing VictorSuite, File-Manager and VictorSMS only through their authorized interfaces.
6. Add PC/VPS deployment profiles, backup/restore and explicit coordinator migration. No public admin listener, no secrets in Git.
7. Verify release APKs and actual hardware; merge only after applicable CI is green.

## Alternatives and consequences
A new agent platform would duplicate existing scheduling and policy mechanisms. A single monolithic APK would remove standalone operation and increase failure blast radius. Reusing the current coordinator avoids both, but requires cross-repo contract testing and a deliberately limited client API. If the coordinator is offline, shared jobs wait; local apps keep working. No high-availability or physical-device reliability is claimed.

Machine-readable role registry: [control-plane.json](control-plane.json). Validation: `python3 scripts/check-control-plane.py`.
