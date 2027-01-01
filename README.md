<div align="center">

<p>
  <img src="assets/logo.png" alt="Victorious Fleet logo" width="280" />
</p>

# Victorious Fleet

**Monorepo of all Victorious Framework apps** — each `apps/<name>` is a git submodule (or a stub) pointing at the live repo.

<p>
  <a href="https://victorious-framework.pages.dev"><img src="https://img.shields.io/badge/Victorious_Framework-Website-00E5FF?style=for-the-badge&labelColor=0B0F1A&color=00E5FF" alt="Victorious Framework website" /></a>
  <a href="https://www.instagram.com/sudo.victorious00"><img src="https://img.shields.io/badge/Instagram-@sudo.victorious00-00E5FF?style=for-the-badge&logo=instagram&logoColor=00E5FF&labelColor=0B0F1A&color=00E5FF" alt="Instagram @sudo.victorious00" /></a>
  <a href="https://github.com/Victorious93"><img src="https://img.shields.io/badge/GitHub-Victorious93-FF2BD6?style=for-the-badge&logo=github&logoColor=00E5FF&labelColor=0B0F1A&color=FF2BD6" alt="Victorious93 on GitHub" /></a>
</p>

Separate apps. One controller. Shared fleet standards.

[VictorExtensions preview](victor-extensions/README.md) · Offline package validator and examples for VictorRoot, VictorFiles and VictorSuite.

</div>

## Overview

**Core architecture:** [Unified control plane (ADR-001)](docs/architecture/ADR-001-control-plane.md) · [Machine-readable ownership registry](docs/architecture/control-plane.json). This is a proposed ownership contract, not runtime verification or a complete app roster.

This repository is the **index** for the Victorious fleet. It does not vendor app source; it records canonical submodule URLs so agents and humans can clone the whole set (where access allows).

| Role | Detail |
|:--|:--|
| **Controller** | [droidcommand-AI](https://github.com/Victorious93/droidcommand-AI) |
| **Status / feed** | [fleet-manifest](https://github.com/Victorious93/fleet-manifest) (`ROADMAP.md`, `fleet-manifest.json`) |
| **Profile roster** | [Victorious93/Victorious93](https://github.com/Victorious93/Victorious93) |
| **Site** | [victorious-framework.pages.dev](https://victorious-framework.pages.dev) |

> Status labels below are taken from [fleet-manifest/ROADMAP.md](https://github.com/Victorious93/fleet-manifest/blob/main/ROADMAP.md) (synced Oct 27, 2026) and have **not** been re-verified in this README pass. Submodule pointers were last updated 30 October 2026. Package IDs prefer **build.gradle(.kts) `applicationId`** when present.

### Victor Assistant and the fleet

The [personal AI plan](https://github.com/Victorious93/droidcommand-AI/blob/main/docs/VICTOR_ASSISTANT.md) keeps Victor Assistant inside DroidCommand AI. **VictorOS** is reserved for the proposed experience across apps. It has no new installation requirement or control authority.

| Responsibility | Owner |
|---|---|
| Review personal notes, demonstrate a task and approve a lesson | Victor Assistant |
| Check Android permissions and perform approved actions | DroidCommand AI on the target phone |
| Operate the physical command center and rack | PyraClaw |
| Schedule fleet jobs, evaluate models and coordinate approved training | VictorLinux |
| Provide optional specialist help, terminal access and home shortcuts | VictorBots, VictorSuite and VictorLaunch respectively |

**Fleet Guide.** On builds with Memory Vault, open Victor Assistant, select a topic and save a note. Select an imported local model to ask one question with that note. A saved preference gives no app permissions. Pairing a device does not transfer the personal profile.

**Teach a task.** On builds with [Apprentice Mode](https://github.com/Victorious93/droidcommand-AI/pull/640), open **Victor Assistant → Apprentice Mode → Try a pull request example**. Check the proposed steps, correct the stop rule and review the draft. Reject it or save it on the phone. To rehearse, select a local model first, then reopen the lesson and try a fictional case where the tested commit is out of date. Victor should ask for current results. This exercise has no repository access and cannot execute a workflow.

Typed demonstrations and practice remain separate from model training. Passive observation, the planned Skill Library, Personality Studio, Dream Mode and cross-device profile transfer still need work.

## Apps

| | App | Package id | Status | Type |
|:-:|:--|:--|:--|:--|
| <img src="assets/logos/droidcommand-logo.png" width="40" alt="" /> | [droidcommand-AI](https://github.com/Victorious93/droidcommand-AI) | `ai.droidcommand.app` | CI green / awaiting device test | submodule |
| <img src="assets/logos/hackerai-logo.png" width="40" alt="" /> | [HackerAI-Commander](https://github.com/Victorious93/HackerAI-Commander) | `ai.hackerai.companion` | CI green | submodule |
| <img src="assets/logos/pentest-swarm-logo.png" width="40" alt="" /> | [Pentest-Swarm-AI](https://github.com/Victorious93/Pentest-Swarm-AI) | `ai.pentestswarm.companion` | CI green [Likely] | submodule |
| <img src="assets/logos/edl-commander-logo.png" width="40" alt="" /> | [EDL-Commander](https://github.com/Victorious93/EDL-Commander) | `ai.edlcommander.companion` | scaffold / CI | submodule |
| <img src="assets/logos/rootforge-logo.png" width="40" alt="" /> | [rootforge-os](https://github.com/Victorious93/rootforge-os) | `ai.rootforge.os` | CI green | submodule |
| <img src="assets/logos/file-manager-logo.png" width="40" alt="" /> | [File-Manager](https://github.com/Victorious93/VictorFiles) | `ai.victorious.filemanager` | CI green (rename landed) | submodule |
| <img src="assets/logos/victorious-keyboard-logo.png" width="40" alt="" /> | [Victorious-Keyboard](https://github.com/Victorious93/Victorious-Keyboard) | `com.victorious.keyboard` | CI green / merging | submodule |
| <img src="assets/logos/victorious-flash-logo.png" width="40" alt="" /> | [victorious-flash](https://github.com/Victorious93/victorious-flash) | `com.victorious.flash.android` | CI green (desktop) | submodule |
| <img src="assets/logos/victorious-mesh-logo.png" width="40" alt="" /> | [victorious-mesh](https://github.com/Victorious93/victorious-mesh) | `com.victorious.mesh` | CI green | submodule |
| <img src="assets/logos/victorious-browser-logo.png" width="40" alt="" /> | [victorious-browser](https://github.com/Victorious93/victorious-browser) | `com.victorious.browser` | CI green | submodule |
| <img src="assets/logos/victorsms-logo.png" width="40" alt="" /> | [victorsms](https://github.com/Victorious93/victorsms) | `com.victorious.sms` | CI green / feature-rich (not device-tested) | submodule |
| <img src="assets/logos/victorlaunch-logo.png" width="40" alt="" /> | [victorlaunch](https://github.com/Victorious93/victorlaunch) | `com.victorious.launch` | CI green | submodule |
| <img src="assets/logos/victorspoof-logo.png" width="40" alt="" /> | [victorspoof](https://github.com/Victorious93/victorspoof) | `com.victorious.spoof` | scaffold | submodule |
| <img src="assets/logos/victorsuite-logo.png" width="40" alt="" /> | [VictorSuite](https://github.com/Victorious93/VictorSuite) | `com.termux` | CI green / not device-tested | submodule |
| <img src="assets/logos/kyc-auditlab-logo.png" width="40" alt="" /> | [KYC-AuditLab](https://github.com/Victorious93/KYC-AuditLab) | `com.identityshield.companion` | blocked (policy hold) | submodule |
| <img src="assets/logos/bakerpi-logo.png" width="40" alt="" /> | [BakerPi-Installer](https://github.com/Victorious93/BakerPi-Installer) | n/a (host tool) | CI green | submodule |
| <img src="assets/logos/fleet-orchestrator-logo.jpg" width="40" alt="" /> | [fleet-manifest](https://github.com/Victorious93/fleet-manifest) | n/a (manifest) | docs / feed | submodule |
| <img src="assets/logos/victormodem-logo.png" width="40" alt="" /> | [victormodem](https://github.com/Victorious93/victormodem) | hardware (no pkg yet) | planning / scaffold | submodule |
| <img src="assets/logos/pyraclaw-logo.png" width="40" alt="" /> | [pyra-claw](https://github.com/Victorious93/pyra-claw) | `com.victorious.pyraclaw` *(companion)* | hardware previews built, bench tests pending | submodule |
| Hardware | [VictorKVM](https://github.com/Victorious93/VictorKVM) | n/a (appliance) | [private server preview](https://github.com/Victorious93/VictorKVM/blob/main/ROADMAP.md) | submodule |
| <img src="assets/logos/victorcam-logo.jpg" width="40" alt="" /> | [victorcam](https://github.com/Victorious93/victorcam) | `com.victorious.cam` | scaffold (OBS-style virtual cam) | submodule |
| | [victormango](https://github.com/Victorious93/victormango) | `com.victorious.mango` | scaffold (GL.iNet Mango companion; RPC auth real, features stubbed) | submodule |
| | [victortaskbar](https://github.com/Victorious93/victortaskbar) | `com.victorious.taskbar` | MVP scaffold with official logo (desktop-style taskbar) | submodule |
| | victortrade 🔒 | `com.victorious.trade` | scaffold / planning (initial commit) — crypto-bots hub: exchange APIs + self-hosted + on-chain | submodule |
| | [VictorVault](https://github.com/Victorious93/VictorVault) | `com.victorious.vault` | Phase 1 offline vault, CI green / not device-tested; not security-reviewed, test logins only (from the VictorVault README, Dec 29; not yet in fleet-manifest) | submodule |

🔒 = private repo (submodule URL recorded; clone needs access). victortrade is private. victormodem is public.
VictorTrade (private 🔒), VictorMango, and VictorTaskbar were added as submodules on Oct 27. VictorVault (offline password manager, GPL-3.0) was added on Dec 29, 2026.

### VictorSuite companions (optional, not submodules)

[VictorSuite](https://github.com/Victorious93/VictorSuite) can work with seven optional companion apps, which are Victorious forks of the Termux plugin apps. **None of them is required**, and each companion is its own app. They are listed here for visibility only and are **not** added as submodules, so `.gitmodules` is unchanged. Details: [VictorSuite companion ecosystem](https://github.com/Victorious93/VictorSuite/blob/main/docs/COMPANION_ECOSYSTEM.md).

| Companion | Package id | Built into VictorSuite | Status |
|:--|:--|:--|:--|
| [VictorX11](https://github.com/Victorious93/VictorX11) | `com.termux.x11` | No | public fork; no GitHub Release; not device-tested |
| [VictorGUI](https://github.com/Victorious93/VictorGUI) | `com.termux.gui` | No | public fork; no GitHub Release; not device-tested |
| [VictorFloat](https://github.com/Victorious93/VictorFloat) | `com.termux.window` | No | public fork; no GitHub Release; not device-tested |
| [VictorWidget](https://github.com/Victorious93/VictorWidget) | `com.termux.widget` | Yes (standalone app stays optional) | public fork; no GitHub Release; not device-tested |
| [VictorBoot](https://github.com/Victorious93/VictorBoot) | `com.termux.boot` | Yes (standalone app stays optional) | public fork; no GitHub Release; not device-tested |
| [VictorStyling](https://github.com/Victorious93/VictorStyling) | `com.termux.styling` | Yes (standalone app stays optional) | public fork; no GitHub Release; not device-tested |
| [VictorAPI](https://github.com/Victorious93/VictorAPI) | `com.termux.api` | Yes (standalone app stays optional) | public fork; no GitHub Release; not device-tested |

Package ids are the upstream Termux ids, as listed in VictorSuite's companion catalog. Checked Dec 10, 2026: all seven repos are public forks with 0 GitHub Releases. A shared-user Termux plugin must be signed with the same key as VictorSuite; signing and device compatibility are still unverified.

## Structure

```text
victorious-fleet/
├── README.md
├── .gitmodules
├── assets/logos/          # fleet app logos
└── apps/
    ├── droidcommand-AI/   # submodule → Victorious93/droidcommand-AI
    ├── …
    ├── VictorCam/         # submodule on main (victorcam)
    ├── VictorMango/       # submodule (victormango)
    ├── VictorTaskbar/     # submodule (victortaskbar)
    ├── VictorTrade/       # submodule (victortrade, private)
    ├── VictorVault/       # submodule (VictorVault)
    ├── …
```

`.gitmodules` is the source of truth for submodule paths and URLs.

## Clone / update

```bash
git clone --recurse-submodules https://github.com/Victorious93/victorious-fleet.git
# or after a plain clone:
git submodule update --init --recursive
```

Submodules that point at **private** repos will not clone without access. That is expected — the pointer still records the canonical URL.

There is **no root Gradle/Cargo workspace** here. Build each app inside its own submodule using that repo’s documented entrypoints (`./gradlew`, Python `requirements.txt`, etc.).

## Related

- Fleet site: https://victorious-framework.pages.dev  
- Instagram: https://www.instagram.com/sudo.victorious00  
- Status roadmap: https://github.com/Victorious93/fleet-manifest/blob/main/ROADMAP.md  
