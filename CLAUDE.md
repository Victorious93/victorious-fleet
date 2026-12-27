# CLAUDE.md — victorious-fleet

Notes for AI coding agents working in this repository.

## What this repo is

The **index** of the Victorious fleet. It holds no app source: each `apps/<name>` is a git submodule pointing at the
app's own repo (27 today). `.gitmodules` is the source of truth for paths and URLs. It also holds the proposed
control-plane ownership contract: [docs/architecture/ADR-001-control-plane.md](docs/architecture/ADR-001-control-plane.md)
and the machine-readable [docs/architecture/control-plane.json](docs/architecture/control-plane.json).

The repo is **public**.

## Rules

1. **Index only.** Never vendor app source here. Build and change each app in its own repo; here you only move a
   submodule pointer, edit the README table or the control-plane registry.
2. **Status labels come from [fleet-manifest](https://github.com/Victorious93/fleet-manifest).** Do not invent a
   status. If you change one, say where it came from and when.
3. **Keep the registry valid.** Run `python3 scripts/check-control-plane.py` after editing `control-plane.json`;
   CI (`control-plane.yml`) runs the same check on every PR.
4. **Private repos stay private.** A private app may appear with its submodule URL and the 🔒 mark, but do not copy
   anything else about it into this public repo.
5. **Standalone apps.** Every app must work without the fleet. Listing an app here is a catalog entry, not an
   integration: do not add fleet wiring to an app because it appears in this index.
6. No releases, tags or deploys without the owner's say-so.

## Adding an app

1. `git submodule add <url> apps/<Name>` (use the repo's canonical URL).
2. Add a row to the README's Apps table: logo in `assets/logos/`, link, package id, status from fleet-manifest, type.
3. If the app owns a control-plane responsibility, add it to `control-plane.json` and run the check script.

## Standalone apps kept out

MatchVictorious and VictoryPed are standalone apps with no ties to the fleet (owner, 2026-12-12). Do not add them
to this index.

The gaming repos form a separate group, the **Victorious Arcade** (owner, 2026-12-13): Dolphin-V, Shipwright-Ports-V,
Vita3K-Android-V, VictorLink64, victorops-zombies, BOZ, VictorBreach,
VictorQuest and any other gaming repo. Do not add them to this index.

---
*Victorious Framework*

## Standing documentation rule

Whenever you add a feature, add new code, or merge a PR that changes behavior in this repo, you MUST:

1. Update this repo's README to mirror the change, so a reader knows what the project does now.
2. Record the change for the Fleet Guide handbook (the offline fleet to-do manual maintained by the Fleet Guide bot), so the handbook stays current.

Shared fleet standard: [victorious-fleet CLAUDE.md](https://github.com/Victorious93/victorious-fleet/blob/main/CLAUDE.md) and [fleet-manifest ROADMAP.md](https://github.com/Victorious93/fleet-manifest/blob/main/ROADMAP.md).
