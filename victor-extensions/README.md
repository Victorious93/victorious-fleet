# VictorExtensions · v1 preview

Review portable cards, themes and diagnostic plans offline using Python 3.10 or newer. The validator outputs a dependency-ordered JSON report with a SHA-256 digest of each input. It never installs a package, runs steps, contacts a service or grants access. The examples describe proposed integrations. No Android host currently consumes this preview.

## Try it

From the repository root run

```sh
cd victor-extensions
python3 -m unittest -v
python3 victor_extensions.py --host VictorRoot examples/review.vflow examples/health.vext examples/night.vtheme
python3 victor_extensions.py --host VictorFiles examples/archive.vext
python3 victor_extensions.py --host VictorSuite examples/plugins.vflow
```

Try omitting health.vext in the first review. The CLI reports the missing dependency on stderr and exits 1 without writing a partial report. A successful review exits 0. Compare each digest with an independent trusted reference. A digest alone cannot verify the publisher.

## Package contract

One UTF-8 JSON object per file, at most 65,536 bytes. No archive extraction, remote URLs for resources, executable fields or embedded runtime. Reject duplicate keys, unknown fields and schema versions other than integer 1. The extension must agree with the kind. See [a complete example](examples/health.vext).

| Field | Rule |
| --- | --- |
| schema | 1 |
| kind | extension (.vext), theme (.vtheme) or flow (.vflow) |
| id | Two to four dot-separated ASCII segments, each starting with a lowercase letter followed by up to 31 lowercase letters, digits or hyphens |
| version | Three decimal components of up to six digits each, no leading zeros except zero itself |
| name | Printable NFC label, 1–80 characters, no surrounding whitespace |
| host | One of the names below |
| requests | Unique capability names for that host, at most eight |
| requires | Up to 16 other package IDs mapped to exact versions |
| content | Exactly the fields defined for its kind below |

An extension declares a title using the same label rules and one source matching its sole request. A theme declares background, foreground and accent in #RRGGBB and requests nothing. A flow declares steps, an ordered nonempty array of unique capability names matching its requests. Display labels as inert text.

| Host | Proposed capabilities | First host milestone |
| --- | --- | --- |
| VictorRoot | toolbox.summary, modules.summary | Preview a card using a previous scan. Never trigger a root prompt on import. |
| VictorFiles | archive.summary, selection.summary | Review a user-selected file and show its digest and declared access. |
| VictorSuite | plugins.summary, toolbox.summary | Compare requirements with the local plugin inventory before enabling anything. |

Review 1–128 packages for one host. Supply dependencies explicitly. Reject missing or duplicate IDs, version mismatches and cycles. Dependencies cannot transfer permissions to dependents. The report always has publisherVerified false and an empty grants array. Retain existing native module formats separately.

## Before runtime adoption

Follow [the fleet ownership decision](../docs/architecture/ADR-001-control-plane.md). Build cross-language conformance tests for the Android readers, verify publisher signatures against trusted keys, bind approval to a specific package digest and host, and support revocation. Never dispatch a capability based on a manifest alone. No WebUI or script interpreter is included.
