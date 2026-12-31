# AuditThis

AuditThis is a set of prompts wrapped in a skill and a plugin that direct an AI assistant to
plan and then run an evidence-based assessment of something a person wants to audit, against
openly published security, governance, privacy and quality references. That can be a project,
a system, an application or a service they own, or something they use but do not own and want
to review from outside. Every finding cites a named source with the evidence for it and points
to what to remediate and how to verify it. This repository holds the plugin and the skill at
version 2.32.1; the site is https://auditthis.ai/.

## What is here

- `plugin/auditthis/`: the plugin, with its manifest in `plugin/auditthis/.claude-plugin/plugin.json`.
- `plugin/auditthis/skills/auditthis/`: the skill. `SKILL.md` is its entry point; `references/`
  holds the method (`METHOD.md`), the 3 prompts (`plan.md`, `audit.md`, `review.md`), the reference
  register (`references.yml`) and the modules (`modules/privacy.md`, its companion
  `modules/privacy-assessment.md`, `modules/crypto-pqc.md`, its companion
  `modules/crypto-pqc-assessment.md`, and the GRC Library index `modules/grc-library-index.yml`).
- `report-schema.json` and `records-schema.json` in the skill folder: the shapes of a findings report
  and of an audit's records file; `validate_report.py` checks a report against the first, with the
  Python standard library only.
- `RELEASE-NOTES.md`: what each release corrects, and what to do with an older report.

## Install

In Claude Code, add the jposluns plugin marketplace, then install the `auditthis` plugin from it:

```
/plugin marketplace add jposluns/plugins
/plugin install auditthis@jposluns
```

https://auditthis.ai/install/ is the single source for every install route, the skill-only archive
included.

## Verify a download

The release record is https://auditthis.ai/downloads/SHA256SUMS, with the SHA-256 of every current
archive; it is linked here, not copied.

## Licence

The Apache License 2.0 (`LICENSE`); `NOTICE` records what is under other terms.

## Contact

Issues are open to anyone, on everything about AuditThis. A security problem
never goes into a public issue: report it at https://posluns.ca/security/.

Pull requests are welcome. If yours is accepted, you are named as a contributor of the project.

You can also propose a reference by email, as https://auditthis.ai/ describes.
