# auditthis

auditthis is a method, 3 prompts and a reference register for planning, running and scoping an
evidence-based assessment of anything a person wants to audit, against openly published security,
governance, privacy and quality references. This repository holds the plugin and the skill at
version 2.25.0; the site is https://auditthis.ai/.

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
- `.claude-plugin/marketplace.json`: a catalog that names the plugin at `./plugin/auditthis`.

## Install

Add this repository, `jposluns/auditthis`, as a plugin marketplace in Claude Code and install `auditthis` from it, or follow
https://auditthis.ai/install/ for the other routes, the skill-only archive included.

## Verify a download

The release record is https://auditthis.ai/downloads/SHA256SUMS, with the SHA-256 of every current
archive; it is linked here, not copied.

## Licence

The Apache License 2.0 (`LICENSE`); `NOTICE` records what is under other terms.

## Contact

This repository takes no outside issues or pull requests. Propose a reference by email, as
https://auditthis.ai/ describes, and report a security issue at https://posluns.ca/security/.
