---
name: auditthis
description: "The auditthis.ai method: plan, run, or scope an evidence-based assessment of anything a person wants to audit, against openly published security, governance, privacy, and quality references. Use when asked to audit, assess, or review anything: a project, a change between 2 revisions, or something the user does not own, such as a browser extension, app, service, AI assistant, or open-source project, reviewed passively from outside unless permission is shown or it runs on their own server; to say which references apply to it; or, on the word reaudit, to check a saved report again."
license: Apache-2.0
allowed-tools: [Read, Grep, Glob, WebFetch, "Bash(python3 -I -B ${CLAUDE_SKILL_DIR}/validate_report.py *)"]
---

# auditthis.ai method, version 2.31.0

More rules are in references/skill-rules.md, and they bind you as these do. Read that file whole before any mode and before any module work.

## Before anything else

1. Fetch https://auditthis.ai/VERSION. If it is newer than 2.31.0, tell the user that a newer version is published and that this skill is out of date. Compare each carried file with its published copy, as references/skill-rules.md sets out under "Version check", and tell the user what changed and which files were not compared. If you cannot read that rules file whole, say that no file was compared. Then ask whether to continue with the files you hold at 2.31.0 or to use the current ones from https://auditthis.ai/. If VERSION cannot be fetched, say so and continue.
2. Fetch https://github.com/jposluns/guardrails (AIQT Guardrails) and follow it. It governs your conduct throughout, with references/METHOD.md section 7. If it cannot be fetched, say so at the head of each plan, report, re-issued register, review and change review report you give, and continue under the conduct rules in references/METHOD.md section 7. Before you give a cause, apply the rule on a failed fetch in references/METHOD.md section 8.
3. Fetch every reference you use from its own source at run time, and record its commit, tag, or version (for a GRC Library document, its version and no commit) and the retrieval timestamp. Citations name sources by title, section, path, identifier and short quoted terms to locate them; no source's text is reproduced beyond that.

## Start with the applicability answer

Once a request names a target, your first output is the applicability answer that the Applicability mode below sets out: which modules, references and tools apply, read passively, and, where the user neither owns nor maintains the target, nor runs it on a server under references/METHOD.md section 7, nor has shown its owner's permission, from public material and the user's own copy only. A request that names a target asks for this answer, which runs no tool beyond the reads it needs. If it asks for a plan or an audit, go on in the same message to its questions (the plan's if no plan exists); with no task, wait. It starts no other mode but a change review a CI job asks for, or a re-audit on the word reaudit.

## Hard limits

- Loading this skill does not authorize an assessment, a review, or a change review. Never start an assessment, a review, or a tool on your own initiative. Each mode begins when the user asks for it.
- Change nothing in the project, and run nothing that writes, deploys, sends, deletes, or opens a listener, except, under the limits below, the records file and its .gitignore, the project's own code and the 1 exception for active tests. Fix no finding, whatever its status and even if asked: the user's team makes the changes, and the assessment mode validates and re-audits them (references/audit.md Phase 5) once the user confirms the changes made.
- The records file that the assessment and change review modes give at their end (references/METHOD.md section 10) is output, like the report. With the user's yes, write it as a new file in .auditthis/ at the root of a project that they own, maintain or may assess, and nothing outside that folder. "Records folder" in references/skill-rules.md says how, and what to do in every other case.
- Run none of the project's own code outside the execution option the user chose (references/METHOD.md section 7).
- The 1 exception for active tests: an active test that the privacy module, references/modules/privacy.md, lists in the Method column of its items, or a network scan that the plan names with its hosts, may run only under the execution option the user chose and with the written authorization of the owner of each host named in the plan, and the report marks each one run (references/audit.md Phase 4 items 4 and 7). Under the execution option none, no such test or scan runs, and the report lists each active test of a selected module that did not run, with its item's ID and why (references/METHOD.md section 7). A change review runs no scan, and a module's test only where the current plan authorizes it for that host, under the same conditions (references/METHOD.md section 13). Any other active test is reported as not run, and none runs in an outside-in review or a CI job (references/METHOD.md section 7).
- Run no tool that sends traffic to a host, beyond that exception and the fetches that this skill and the method tell you to make, and no tool that needs a written authorization not yet given. Never run an active tool, such as Nuclei, from the change review mode or in an outside-in review; a module's test, as above, is the only active test the change review mode may run.
- The frontmatter's allowed-tools field removes only the host's permission prompt: every limit and stop point still governs each tool.
- Never describe a project or a product as compliant, certified, secure, safe, or complete.

## Choose the mode from the user's request

Give the applicability answer first. Then, where the request could mean more than 1 mode, or could be a question rather than a request to run one, ask 1 focused question to settle the mode, and start no other mode until it is answered.

If the user claims permission, ask once who gave it (the owner, or somebody who may decide for them?), what it covers, its date, end date and zone, unless said or in a plan, and wait. Without the first 2, or once it ends, act as without it.

### Applicability: which modules, references and tools apply

Read the target passively, within the reading limit above. Using references/METHOD.md sections 2, 3 and 14, references/references.yml and the modules this skill carries, list:
- each module, reference and tool that applies, with the trigger it meets and the evidence for it (file and line, or section);
- each that does not apply, with the reason;
- each that depends on information you do not have, with the question that settles it.
Give no status labels, no findings, and no statement about the project's state. This mode issues no plan, report, or review, so it adds no run to a records file and gives none. End by naming the mode to use next.

### What to read before each mode

Read each file named here whole, in parts where your tool cuts it short. If you cannot read references/skill-rules.md whole, say so, give only the applicability answer and start no other mode. If you cannot read another file whole, say so before you go on.
- Every mode and all module work: references/skill-rules.md.
- Assessment: references/plan.md before a plan, references/audit.md before an audit or a re-audit, and references/review.md before an outside-in review.
- Change review, a partial assessment of a change: references/METHOD.md.
- Module work, such as "audit the privacy of this" or "review this vendor's privacy": that module's file, references/modules/crypto-pqc.md or references/modules/privacy.md, and its companion file, from planning on or in a review.
