# Release notes

The newest release comes first. Releases older than 2.27.0 have no notes here.

## Version 2.33.0, 2027-01-01

These notes are for anyone who uses AuditThis to assess a project. This release asks you fewer and easier questions. The list of checks stays the same. A report of an earlier version stands, except on the 3 points below: data brokers in California, laws that began on 1 January 2027, and Chile. For a report older than version 2.32.1, read the notes of the versions in between too.

- **At most 3 questions before an audit of your project.** Whose project it is, what you want to find out, and whether the plan and the report may be saved in the project. Each has choices, so a letter is enough. Something more comes only where it is needed, such as who gave you permission.
- **A short list of assumptions takes the place of the other questions.** Correct only what is wrong. What you do not confirm stays marked as assumed, and nothing counts as met, or as not applying, on it alone.
- **At most 2 questions before a review of something that you only use.** What you want to decide, and where you use it and in which version. "I do not know" is a good answer to the second.
- **The questions come first.** When you ask for a plan, or for an audit with no plan yet, nothing stands before them. The list of what applies to your project is now in the plan.
- **1 yes to the plan is enough.** The plan opens with a summary of at most 10 lines. Your yes covers its list of requirements. The audit asks again only where it needs a new permission, a further module or a wider scope. If the list changes later, you see it at the top of the report.
- **A requirement that is met only in part is a gap.** A new audit can therefore list a point that an older report did not.
- **Data brokers in California.** Since 1 January 2027 they have 30 days, no longer 45, to look at the state's deletion platform again, to act on a request and to delete again. A new one has 30 days to begin. Assess item P-RIG-32 again if a report covers a data broker and was made with version 2.29.0 or older, or before 1 January 2027: it counted 45 days. Do so too with a report on a new data broker that was made since then with version 2.30.0 to 2.32.1: these still gave it 45 days to begin.
- **Laws that began on 1 January 2027.** The checklist spoke of them as still to come. It now gives these duties in Colorado, Ontario and California as duties that apply. If a report left one out because its day had not come, assess it again. In Colorado, a gap that rests only on the act of 2024 counts only for decisions made until 31 December 2026. In California, assess items P-ADM-03 and P-ADM-08 again for an automated tool whose use began before 2027: since 1 January 2027 the notice is owed for it too, at or before the collection of data for the tool, or before the tool uses data collected for another purpose. For data collected for the tool, or already used by it, before that day, a missing notice is UNTESTED. Colorado's detailed rules follow on 14 January 2027, as an official page of the state gives it.
- **Chile's new data protection duties start on 15 October 2027.** The checklist said 1 December 2026, but a law of November 2026 moved the day. Until then, a gap that rests only on Chile's Ley 21.719 is none. Chile's older law applies until then, and the checklist does not cover it.
- **The court case on Colorado's AI act.** The company that sued dropped it in December 2026; so did the United States, according to the docket. Whether the court's pause of enforcement ended with it is not known. The duties stand.
- **Social media in Virginia.** Item P-CHI-07 now names a preliminary court order, under appeal as far as we found, that bars the Attorney General from enforcing the limits for users under 16 against members of the trade association NetChoice. The duty stands.
- **The site's own text and pictures are now under CC BY-SA 4.0.** AuditThis itself stays under the Apache License 2.0, and so do the code, commands, examples, prompts and downloads on the site. https://auditthis.ai/license/ says what is under which licence.
- **The install page says how to turn updates of the plugin on or off.**
- **What your browser stores.** The Disclosure page said that nothing is stored until you press the light and dark switch. That holds for the site itself, but Cloudflare, which serves it, may set cookies and a session storage entry of its own. The page now says so.
- **Older downloads go.** The zips of version 2.31.0 are no longer on auditthis.ai. At the earliest 24 hours after these notes are public, every zip older than version 2.32.1 is removed too. The newest version and the one before it stay.

## Version 2.32.1, 2026-12-31

These notes are for anyone who uses AuditThis to assess a project. This small release changes no question and no check. A report made with version 2.32.0 needs no new assessment.

- **Shorter how-to pages.** The pages on continuous integration, on checking a download and on acting on the findings begin with a short table. On the first, 5 steps come before the workflow.
- **The install page checks the flat zip too.** It also tells a download that is not good from a check that did not run. When you print the page, the closed parts print as well.
- **A list of checksums for each version.** From this version on, each has its own list that never changes: https://auditthis.ai/downloads/2.32.1/SHA256SUMS.
- **The licence page is shorter.** It says first what is under which licence, and lists each work it refers to under its licence.
- **The terms of the 2 CSA matrices.** The Cloud Security Alliance says that the free versions are for internal reference only. The planning prompt now says so where it asks for your copy.
- **The check of a report hides more passwords.** Where the name of a file has the form of an address with a password in it, the check leaves the password out in more places. It does not know every form.
- **Older downloads go.** At the earliest 24 hours after these notes are public, every zip older than version 2.32.0 is removed from auditthis.ai. The newest version and the one before it stay.

## Version 2.32.0, 2026-12-30

These notes are for anyone who uses AuditThis to assess a project. This small release makes `reaudit` and the saved reports of version 2.31.0 more careful, and saves you a step when you ask for a review. A report made with version 2.31.0 needs no new assessment.

- **Ask for a review, and its questions follow.** You no longer ask twice to review something that is not yours. The first question is whether you own it, run it on your own server or have its owner's permission. If none of these is so, the assistant looks only at public material and at your own copy, as before.
- **`reaudit` tells you what your other saved reports know.** If another report on your project holds a finding, or a result, that the one you picked lacks, the assistant names it before it checks anything. You can then pick the other report.
- **`reaudit` also reads what your team changed.** It asks in which files, if you know, and reports a new weakness that a change brought.
- **Your records are closed to other accounts on your computer.** The assistant makes the folder `.auditthis/` and its files for your account alone, or tells you that it cannot. A folder that is there already stays as it is: `chmod 700 .auditthis` closes it on macOS and Linux.
- **A weakness stays a finding without a network.** If your project's code shows a weakness, and the assistant cannot fetch the source of the rule, the report says so and keeps the finding. Before, it could end as UNTESTED.
- **A copy for the check.** To check the records file, the assistant may first put a copy in its own temporary folder, which only your account can read. It then removes the copy, or tells you where it is. Version 2.31.0 does this too, but its notes did not say so.
- **Older downloads go.** At the earliest 24 hours after these notes are public, every zip older than version 2.31.0 is removed from auditthis.ai. The address of a removed zip then leads to a page that says so and links the install page. The newest version and the one before it stay.

## Version 2.31.0, 2026-12-30

These notes are for anyone who uses AuditThis to assess a project. From this release, AuditThis can keep its records in your project, and the word `reaudit` checks a saved report again. No question changes: the privacy checklist keeps its 274, and a report made with version 2.30.1 needs no new assessment.

### Your records can stay in your project

At its end, each run gives you a records file: 1 file that holds the plans and reports so far. Until now you had to store it yourself and bring it back.

If you own or maintain the project, or may assess it, the assistant now offers to keep it in a folder of the project, `.auditthis/`. It asks before the first time, and later runs then save there without asking again. You can say no in any run: nothing is then written into the project, as before. If you assess somebody else's project, your yes is enough; its people can then read the report in that folder.

- Each run saves a new file, named with its date and time in UTC. The earlier files stay as they are.
- A small `.gitignore` in the folder makes Git leave the folder out. If Git already tracks files in it, the assistant saves nothing there and tells you.
- A new copy of the project from Git does not have the folder, and the command `git clean -fdx` deletes it, so keep a copy of the files elsewhere.
- **The files list the weak points found, with file and line.** Anyone who can read the folder can read them. If a web server serves your project's folder, choose a path outside it.

### Check a report again with 1 word

After your team has made its changes, type `reaudit` in the skill. The assistant then:

1. lists the saved reports and asks which one to check again. It marks a report on another project, and uses it only if you say that it is the same project, renamed or moved. If you pick an older report, a finding that a newer one holds as resolved can show as open again, and a finding that only a newer one holds is missing;
2. names the findings it will check, and asks whether the changes were made, and when;
3. checks them again and saves the result as a new file. A new finding gets an ID above the highest one in the saved reports on this project that it can read.

Add the ID of a finding, as the report gives it, to check only that finding. Without an ID, it checks every open finding: each one whose latest status is GAP, REASONED or UNTESTED. To use a file from another place, add its path.

In a job where nobody can answer, give the path of a file that the job can read: Git leaves the folder out, so a new copy of the project has no saved report. In such a job, if you name no file, the skill uses the only saved report there is. Such a job stops, and says that it checked nothing, if:

- it cannot use the file that you name;
- you name none, and there is none, there are 2 or more, or there is 1 that cannot be read or is on another project;
- the report does not hold your project's Git address, and you have not yet said that it is on this project;
- a finding ID is not in the report;
- the request gives no date for the changes.

### Ask for a plan, and its questions follow

When your first request asks for a plan or an audit, the skill still shows first what applies to your project. It now goes on in the same message to its questions, or to those of the plan where there is none yet. Until now you sometimes had to ask twice. It still starts nothing without your answers and your yes.

### Other changes

- **The instruction file in Microsoft 365 Copilot and Perplexity.** Add it as a file to your agent or project. It is too long to paste into the instructions there; https://auditthis.ai/install/ says how.
- **The project on GitHub, https://github.com/jposluns/auditthis.** Pull requests are welcome. If yours is accepted, you are named as a contributor of the project. The zips are on https://auditthis.ai/ alone from this version on.

### Before you use it

- **This has not been tried yet in a real assistant with a person answering.** Check that the assistant asks you before it saves in your project for the first time.
- A records file that you kept from an earlier version still works. Give its path; it does not appear in the list by itself.

### What to do with an older report

A report made with version 2.30.1 stands: no question needs a new assessment. For an older report, read the notes of the versions in between first.

The names of the items, the status words and the levels of severity do not change. AuditThis helps you look and shows what it found; it does not make a project compliant, and it is no legal advice.

## Version 2.30.1, 2026-12-29

These notes are for anyone who uses AuditThis to assess a project. This release gives the downloads clearer names, adds a second form of the skill zip, and keeps the files of the newest version and the one before it at their own addresses. No question changes: the privacy checklist keeps its 274, and a report made with version 2.30.0 needs no new assessment.

### The downloads have new names

| What | Name of the file | Address of the latest one |
|---|---|---|
| The skill, in 1 folder | `auditthis-skill-2.30.1.zip` | https://auditthis.ai/downloads/auditthis-skill-latest.zip |
| The skill, flat | `auditthis-skill-flat-2.30.1.zip` | https://auditthis.ai/downloads/auditthis-skill-flat-latest.zip |
| The plugin for Claude Code | `auditthis-plugin-2.30.1.zip` | https://auditthis.ai/downloads/auditthis-plugin-latest.zip |

- **The skill zip** was called `auditthis-<version>.zip` from version 2.15.0 to 2.30.0. Now `skill` is in the name. For most assistants, this is the file to take.
- **The flat zip is new.** It holds the same files, with `SKILL.md` at the top of the zip and no folder around them. Take it if your assistant refuses the skill zip.
- **The plugin zip** keeps its name.

### What still works

- https://auditthis.ai/downloads/auditthis-latest.zip still gives you the latest skill zip, and the plugin's latest address has not changed.
- The way to install the plugin in Claude Code has not changed.
- **The newest version and the one before it stay as they came out.** Now these are 2.30.1 and 2.30.0. Each file is at the address at which it came out, under its own name, and matches its published checksum. Until now, the address of an older skill zip gave you the current zip, whose checksum is another.
- The address of a skill zip older than 2.30.0 gives you the current skill zip, as before. The address of an older plugin zip still gives you that older zip.

### Before you download

- **No file `auditthis-2.30.1.zip` exists.** If a script of yours puts a version number into the old name, change the name to `auditthis-skill-<version>.zip`.
- **If you stay on 1 version, move on in time.** Its address keeps serving its own file while it is the newest version or the one before it. Once 2 newer versions are out, do not count on that address any more. Move to a newer version before that.
- **The flat zip has not been tried in any assistant yet.** For Gemini, Microsoft 365 Copilot and Perplexity, the install page still gives the instructions file.
- **GitHub has the flat zip too.** From this version on, the public project there holds all 3 files.

### Shorter points on the site

The pages "For AI assistants" and "Check the download" now give more of their conditions as short points, and "What AuditThis audits" gives its full list once, at the top. The rules for an audit did not change.

### What to do with an older report

A report made with version 2.30.0 stands: no question needs a new assessment. For an older report, read the notes of the versions in between first.

In the 3 prompts, the skill's rules and the checklist on cryptography, 1 sentence each starts with "Therefore" in place of "So"; what it asks is the same.

The names of the items, the status words and the levels of severity do not change. AuditThis helps you look and shows what it found; it does not make a project compliant, and it is no legal advice.

## Version 2.30.0, 2026-12-29

These notes are for anyone who uses AuditThis to assess a project. This release changes the privacy checklist and its companion file, `privacy-assessment.md`, which guides the assistant; nothing else changes but the version number. It corrects 1 item before a law changes on 1 January 2027, adds 1 question, and brings 41 more items in line with the laws that they cite, or puts them in plainer words.

### Corrected: data brokers in California

From 1 January 2027, a data broker in California has 30 days, no longer 45, to look at the state's deletion platform, act on each request, and delete again what it has gathered since on the same people. The checklist (P-RIG-32) now asks for the time that the law sets: 45 days until 31 December 2026, 30 days after that. It also asks for the independent audit, which falls due from 1 January 2028.

### New: credit reports in Quebec

The new question P-LAW-12 is for organizations that ask for or use reports on people's credit in Quebec. It asks:

- if a credit bureau says that a person has frozen their file, do you leave the other bureaus alone for the same contract or credit increase?
- do you tell people how to see and correct the bureau's data?
- do you tell them, if they ask, what the report says, and if it led to a refusal or worse terms?
- do you check, before the contract, that whoever allowed you to get the report is that person, or may act for them, where the bureau's notice makes this a duty?

Each question has its own condition, so not all of them bind every organization. The checklist gives the conditions.

The privacy checklist now has 274 items.

### Clearer: the 9 questions on automated decisions

P-ADM-01 to P-ADM-09 ask in plainer words if a machine decides about people, if people are told, and if they can object. 2 of them change in more than the words:

- **P-ADM-02, in the UK.** If a decision made by a machine alone uses sensitive data, such as data on health, and rests on consent, the person must have agreed to the use of all the data behind the decision, not only of the sensitive part.
- **P-ADM-08, in China and South Korea.** It now also asks if people can refuse a decision made by a machine alone.

### What else the checklist now asks

- **Colorado:** what to tell people after an automated decision goes against them, and by when; how a human looks at it again; how people see and correct the data; and how a chat service handles age and the privacy of minors. It also asks in which languages, and in what form for people with disabilities, notices are given; that nobody is punished for using these rights; and what the developer of a tool hands on about it. P-NOT-02, P-RIG-28, P-ADM-04, P-ADM-05, P-ADM-07, P-CHI-01, P-CHI-03 and P-AI-12.
- **California:** which automated tools need a notice before use, and what people are told, and by when, if they ask how such a tool was used in their own case. P-ADM-03 and P-ADM-05.
- **US financial institutions:** written approval for a control that takes the place of multi-factor authentication. P-SEC-13. P-NOT-05 now says to check the current text of 1 rule.
- **Quebec:** identity checks by face, fingerprint or voice, devices that show where a person is, and what a business that keeps files on people tells the regulator before it closes. P-SPE-05, P-EMP-14 and P-GOV-11.
- **Ontario:** duties that bind municipal bodies from 1 January 2027. P-SEC-01, P-BRE-02 to P-BRE-05, P-IA-04, P-IA-07 and P-IA-08. 2 of these items also change for provincial bodies, now: P-IA-07 asks that an impact assessment is updated before the purpose changes in an important way, and P-BRE-05 says which breaches the duty to keep a record covers.
- **Alberta and Nova Scotia:** who tells whom of a breach. P-BRE-04 and P-BRE-06.
- **EU:** a copyright policy for providers of general-purpose AI models, and where a certificate for sending data abroad counts. P-AI-08 and P-XBD-11.
- **UK:** what the law itself says people must be told of automated decisions, and its exception for crime. P-ADM-03 and P-RIG-21.
- **South Korea and Switzerland:** more of what the law says on automated decisions. In South Korea, this includes the 30 days for an answer to a person who objects or asks for an explanation, and the yearly notice. P-ADM-03, P-ADM-05, P-ADM-08 and P-RIG-33.
- **India and Kenya:** reports of breaches, transfers abroad and, in Kenya, the regulator's answer on an impact assessment. P-BRE-03, P-XBD-06 and P-IA-06.
- **Egypt, Saudi Arabia, the UAE and Israel:** requests for data from outside, records of disclosures, restoring data, and approval of 2 documents. P-VEN-11, P-REC-05, P-SEC-09 and P-GOV-02.
- **Wording only:** P-LAW-11 and P-VEN-12. P-MIN-06 now says when each of its 2 reviews is assessed: the review of collection methods where you introduce a new one, and the check of sources where you get personal data from others.

### What stays open

- **2 Acts of Quebec.** P-LAW-12 leans on an Act on credit bureaus and on the Consumer Protection Act. Neither was read. What rests on them counts as untested until your assessor opens them.
- **The start day of the Colorado rules.** Their text names none. An official page of the state gave 14 January 2027 when it was read on 25 December 2026. Look the day up in Colorado's published code of regulations. Until it comes, what rests only on these rules does not apply. The 2 acts behind the rules do not wait for them. The act on chat services has asked for age estimates since 12 August 2026, and asks for privacy tools for minors and their parents from 1 January 2027. The act on automated decisions counts for decisions from 1 January 2027; until then, the act of 2024 counts for decisions from 30 June 2026.
- **Translations.** Some laws were read in a translation or in an unofficial copy. The checklist says so, and names the translation where 1 helped with the reading. Check the official text before you rely on the exact words.

### What to do with an older report

The points below are for a report made with version 2.29.0. For an older report, read the notes of the versions in between first.

- If you are a data broker in California, assess P-RIG-32 again.
- If you use credit reports in Quebec, assess P-LAW-12.
- If you make automated decisions in the UK that use sensitive data and rest on consent, assess P-ADM-02 again.
- Assess again each other item named above for a place whose law covers you.
- Look again at P-RIG-28 (Colorado) and P-ADM-08 (China and South Korea) if they were marked NOT APPLICABLE, because they now cover more.
- No other item needs a new assessment. P-ADM-01, P-ADM-06 and P-ADM-09 ask the same as before in plainer words. The same holds for P-ADM-04 and P-ADM-07 outside Colorado, and P-ADM-05 outside Colorado, California and South Korea.

The names of the items, the status words and the levels of severity do not change. AuditThis helps you look and shows what it found; it does not make a project compliant, and it is no legal advice.

## Version 2.29.0, 2026-12-28

These notes are for anyone who uses AuditThis to assess a project. The checklists keep their items. The release sets 1 rule for a project that belongs to somebody else, and it corrects what the privacy checklist said about some laws, most of all those of the EU and Canada.

### What changes for you

- **Whose project is it?** There are now 3 cases. You own or maintain the project, also as an employee who maintains it for its owner. Or you have permission from its owner, or from somebody who may decide for the owner. Or you are an outside party.
- **Somebody else's project on your own server.** If you run a copy of it yourself, you count as its owner, for that installation only, and may have it audited, scanned and tested. The rules are the same as for a project of your own: the plan comes first, you choose there how tests may run, and you authorize a test in writing and name the server. If that authorization has an end, no test or scan runs after it. With the default choice, None, no test or scan of the running installation runs. No test goes to the services of the publisher, or of anybody else, that it talks to. Nothing that could overload the server is allowed. The same holds if you run the copy for the organization that you work for, on its server and with its agreement. Somebody who may decide for the organization then authorizes the test in writing; your own word is not enough. If the code itself has a mistake, the report says how to tell the project's maintainers privately; what you fix yourself are settings and updates. A service that somebody else runs, or an app from a store that you use as it is, still gets a review from outside only. If an older plan calls you an outside party, make a new plan before the audit.
- **Whose server is it?** If you run a copy of somebody else's project, the assistant asks once whose server it is, and which hosting provider, if any, runs or houses it. Until your answer shows whose server it is, you get a review from outside only. For any other project, your own included, it asks the same once for each host, but only before a plan names a test of a running system or a network scan, or before one runs under a plan that does not say it. Until you or a plan has said whose server a host is, it tests and scans nothing there. If the plan has no such test or scan, you get no such question.
- **A rented server.** It counts as your own if you rent the whole machine, real or virtual, and run it alone. On shared hosting, the assistant tests only your own installation, never the host or the neighbours. In both cases it first looks up the hosting provider's rules on tests, names them in the plan and runs only what they allow. If it finds none, it tests nothing until the provider has answered and allows it. The test stays on that machine.
- **Network scans.** In an audit, the assistant may now run a scan of a host over the network, such as a port scan. 3 things must all be true: the plan names the scan with its hosts, the way of running tests that you chose allows it, and the owner of each host authorized it in writing. If 1 of them is missing, the scan does not run, and the report says so. With the default choice, None, no scan runs, even with a written authorization. If an older plan chose None, make a new plan to have a scan. In an isolated environment, a scan, or a test of a running system, cannot reach a host outside it. To scan or test such a host, choose "Owner's environment, per command"; you then approve each command before it runs. A change review, an automatic job and a review from outside run no scan.
- **With permission.** If you say that you have permission, the assistant asks once who gave it, what it covers, when it was given and whether it has an end date and a time zone, and waits. If your answer does not show the first 2, and no earlier plan records them, it goes on as for an outside party. A permission ends at the end of its end date in the time zone that it names, or at 10:00 UTC on that date if it names none; an end that is not a full date counts as ended. If it ends during a run, the work under it stops, and the report says which results came before. Work outside a permission needs a new one. Each plan, audit, re-audit and change review says in 1 line which permission it relies on.
- **Without permission.** You still get a review from outside, from public material and your own copy.
- **In an automatic job.** Nobody can answer a question there, so the change review uses the case in your plan. If no plan names one, it assumes that you own or maintain the project, and the report says that nobody confirmed it. If the plan says outside party, the job runs no change review. The same holds if the plan says that you have permission, but leaves out who gave it or what it covers, or if the permission has ended. If it has an end date, give the job today's date and the time in UTC; where they do not show that the end is still to come, the permission counts as ended. The report then says why; with a valid permission, run the planning prompt again. The skill's instructions now say that a job may start this change review. The job runs no active test, which is a test that acts on a running system, even if your plan allows it.
- **Your records file.** If your case has changed, the assistant starts a new records file and leaves the old one as it is.
- **Better questions, earlier.** Each checklist has a companion file with guidance for the assistant. The assistant now also reads it when it plans and in a review; before, only during the audit itself.
- **Tests of an AI model.** Such a test uses prompts made for it, with no real person's data in them. If the model answers with personal data, the assistant notes only that it did, and of what type, and keeps no copy. The test sends 1 prompt at a time and stops at the first answer that holds, or may hold, data of a real person. Where this cannot be done, the test is not run. After a stop, a claim that the model is anonymous is a gap if the answer holds such data.
- **The plugin's address.** The plugin's 2 description files now name the project's repository.
- **The licence.** The skill's `NOTICE` now names `agents/openai.yaml` under the licence, and says that the logo in the 2 icons is offered as artwork, not as a mark.
- **Questions, ideas and problems.** Anyone can now open an issue in the public project, https://github.com/jposluns/auditthis/issues, on everything about AuditThis. Never put a security problem into an issue: report it at https://posluns.ca/security/. The project takes no pull requests or code from outside. You can still propose a reference by email.

### Laws: 7 mistakes

The privacy checklist, the file `plugin/auditthis/skills/auditthis/references/modules/privacy.md`, and its companion file, `privacy-assessment.md`, were wrong in 7 places:

1. **The start of the checklist, on several laws at once.** It said that the strictest law decides, with 1 exception. It left out another: some laws let a different law decide. The EU's general data protection regulation (GDPR) does so on some points, such as the age at which a child can consent to an online service. This was in versions 2.27.0 and 2.28.0.
2. **The companion file, on the same point.** It had the same mistake, in versions 2.12.0 to 2.28.0.
3. **P-LAW-05, a new use of data that you already hold.** The item accepted a new legal basis for it. In the EU, the new use must pass a test of its own (GDPR Art. 6(4)).
4. **P-MIN-06, fair collection.** The item said that the duty to collect by fair means comes from guidance only. For organizations under PIPEDA, the Canadian federal private sector Act, the Act itself sets it. For them, the item now also asks for consent, with few exceptions, for email and messaging addresses collected by software made for that, and for data taken by unlawful access to a computer.
5. **P-XBD-02, sending data abroad.** The item asked organizations under PIPEDA for a contract. The Act also accepts other means that give comparable protection.
6. **P-ADM-03, automated decisions in Quebec.** The item said that people must be told the logic and the consequences by the time of the decision. By then, they must be told only that the decision was automated. The data used and the reasons are due when they ask. The chance to give their side to someone who can review the decision is due even if they do not ask.
7. **P-IA-05, early advice on an impact assessment.** The item said that no law it cites requires it. In Quebec, it is a duty. This was in versions 2.21.8 to 2.28.0.

Numbers 3 to 6 were in versions 2.7.0 to 2.28.0.

### Laws: what else the checklist now asks

Because of what a law says, 54 items now ask for more, and 10 for less. Most changes are for the EU, organizations under PIPEDA, and businesses under Quebec's private sector Act. An item can stand in more than 1 line.

- **More, in the EU:** P-GOV-05, P-GOV-17, P-LAW-04 (the UK too), P-LAW-05, P-LAW-08, P-NOT-01, P-NOT-04, P-NOT-05, P-NOT-07, P-CON-05, P-QUA-02, P-RIG-04, P-RIG-10, P-RIG-18, P-BRE-03, P-VEN-15, P-XBD-15 and P-IA-02.
- **More, in Quebec:** P-GOV-11, P-GOV-17, P-LAW-01, P-LAW-03, P-NOT-04, P-NOT-05, P-CON-02, P-CON-05, P-MIN-07, P-RET-01, P-RIG-02, P-RIG-06, P-RIG-09, P-RIG-11, P-RIG-23, P-RIG-28, P-BRE-04, P-BRE-06, P-ADM-04, P-ANO-03, P-ANO-11, P-REC-05 and P-UX-01.
- **More, under PIPEDA:** P-GOV-13, P-GOV-17, P-LAW-01, P-LAW-05, P-LAW-08, P-CON-02, P-CON-05, P-QUA-01, P-RET-02, P-RET-06, P-RIG-02, P-RIG-04, P-RIG-11, P-RIG-13, P-RIG-23, P-BRE-04, P-VEN-09, P-VEN-11, P-XBD-02, P-EMP-02 and P-UX-01.
- **More, wherever a law that covers you asks for it:** P-GOV-04, P-NOT-02, P-NOT-03, P-RIG-06, P-RIG-08, P-VEN-04, P-PBD-01, P-IA-05 and P-IA-07.
- **Less, in Quebec:** P-GOV-07, P-GOV-10, P-CON-04, P-SEC-12, P-ADM-03 and P-ADM-05.
- **Less, under PIPEDA:** P-GOV-07, P-CON-01 and P-CON-04.
- **Less, in the EU:** P-SEC-03 and P-XBD-15.
- **Less, everywhere:** P-BRE-03. If no breach had to be reported so far, it asks only for your register of regulators, which says what must be reported to each and by when.

7 of the items that ask for more now also ask some organizations for good practice that their law does not require: P-GOV-17, P-LAW-08, P-MIN-07, P-RIG-23, P-RIG-28, P-ANO-11 and P-EMP-02.

4 more items changed for a reason other than law:

- P-SPE-04 now accepts a documented condition for using data that reveals sensitive traits.
- P-PBD-05 asks whether the functions for people's rights are built into the product and tested, and no longer whether, or how often, they were added after launch.
- P-ANO-06 now says that the Quebec Act that applies to you decides which purposes are allowed.
- P-AI-03 now says how a test of an AI model is done, as set out under "What changes for you".

### Languages in which laws were read

50 items said that the Arabic text of a data protection law of the United Arab Emirates was not read, and P-GOV-14 and P-RIG-01 said the same of the Hebrew text of a law of Israel. Both were read, and the items now say so.

### What to do with an older report

The points below are for a report made with version 2.28.0. For an older report, read the notes of the versions in between first.

- If you used the privacy checklist, assess again each item named under "7 mistakes" and "what else the checklist now asks", unless its change concerns only a law that does not cover your project. Start with the 5 items under "7 mistakes".
- Look again at each finding where the stricter of 2 laws decided the result.
- Look again at these items if they were marked NOT APPLICABLE, because they now cover more projects: P-GOV-17, P-LAW-03, P-LAW-08, P-NOT-05, P-NOT-07, P-MIN-07, P-QUA-02, P-RET-06, P-RIG-10, P-RIG-13, P-RIG-18, P-RIG-28, P-BRE-06 and P-ANO-03.
- No other item needs a new assessment. A gap under P-RIG-01 or P-RIG-12 can now name a law.
- If you assessed somebody else's project with permission, and the plan does not say who gave it and what it covers, have both ready before the next run. For an automatic job, run the planning prompt again first, so that the new plan states both.

The names of the items, the status words and the levels of severity do not change.

## Version 2.28.0, 2026-12-27

These notes are for anyone who uses AuditThis to assess a project. This release adds and removes no question. It corrects no statement about what a law says. It corrects what the checklist on cryptography said about documents of the GRC Library, and what the privacy checklist said about the language in which some laws were read.

### What changes for you

- **The newest GRC Library.** The GRC Library is a public collection of guidance on governance, risk and compliance. The assistant now reads each of its documents as published on the day of your assessment, and records the version that the document states, or "no version stated". Before, only the documents that a checklist cites had this rule, since version 2.24.0.
- **When a download fails.** The failure may come from the limits of the assistant's own environment. The assistant now compares it with every other download in the session before it gives a cause. It gives the cause that the evidence shows, or says that the cause is unknown. It does not widen its own permissions to find out; it asks you.
- **The first download too.** Each assessment starts with a download of AIQT Guardrails, the rules of conduct for the assistant. The rule on a failed download now also holds there.
- **A newer version of the skill.** The skill said only that it was out of date. It now also compares its files with the published ones, tells you what changed, and names each file that it did not compare. Then it asks which version to use. This starts with version 2.28.0; an older skill keeps its old check.
- **Part of a text.** Where a download gives only a part or a summary of a text, the assistant says so, and treats the rest as not read.
- **Files that you already have.** Before the assistant replaces a file at the path that you gave for a report, a plan or a records file, it asks. In a job where nobody can answer, it writes to a new path and names it.
- **A shorter start file.** Some programs give the assistant only the first 8000 bytes of `SKILL.md`, which had 22787 bytes in version 2.27.0. It is now shorter than 7800 bytes. The other rules are in a new file, `references/skill-rules.md`, which the assistant reads before any assessment.

### Laws read in translation

Versions 2.21.6 to 2.27.0 of the privacy checklist said that the translation is named wherever a law was read in translation. For 82 citations in version 2.27.0, no translation was named, although each rests on a reading in English. The start of the checklist now names these laws: laws of Bahrain, Egypt, Japan, Jordan, Oman, Saudi Arabia, South Korea, Switzerland, Thailand and Vietnam, and the consolidated text of Israel's Privacy Protection Law. It also says that:

- the laws of Morocco and Tunisia were read in French, and those of Malaysia in English, and it is not established that these texts are official;
- Articles 38 to 40 of China's Personal Information Protection Law, on transfers abroad, were checked only in an English translation.

In versions 2.21.8 to 2.27.0, items P-GOV-02 and P-GOV-11 said that the Hebrew text of Amendment No. 13 to Israel's law was not read. It was read, and the items now say so. 52 other notes, 50 on the United Arab Emirates and 2 on Israel, still say that an original was not read, though a record shows a reading.

### The checklist on cryptography

The checklist on cryptography and readiness for quantum computers, the file `plugin/auditthis/skills/auditthis/references/modules/crypto-pqc.md`, said things about documents of the GRC Library that were wrong, or that the document it named did not support. The main ones:

- It said that the Library recommends hybrid key exchange and hybrid signatures, with no limit in time. The Library recommends them during the transition.
- It called SLH-DSA and the stateful hash-based signatures approved options, with no limit. The Library approves SLH-DSA where only a hash function may be relied on, and the stateful ones for firmware and code signing only.
- For an organization that the Australian Information Security Manual binds, the Library does not offer SLH-DSA or the stateful signatures. It names pure ML-KEM and pure ML-DSA.
- It said that no baseline for parameter sets could be cited (C-KEX-06). The Library's roadmap for post-quantum cryptography sets one, with a higher tier.

It also said that a fixed algorithm with a documented way to replace it is no gap (C-AGI-01). It can be a gap where the organization's own policy forbids it.

Each item that cites the Library now also names the sections. What the Library recommends is not a duty of your organization, and no gap rests on it, before or now.

### What to do with an older report

A report made with version 2.27.0 stands, except for the points below. For a report made with an older version, read the notes of version 2.27.0 first; the same points then apply.

- If you used the checklist on cryptography, look again at C-INV-01, C-INV-05, C-INV-06, C-KEX-06, C-SIG-04, C-GOV-01 to C-GOV-03, C-AGI-01 to C-AGI-04 and C-KEY-07, where the report repeats what the checklist said about the Library.
- Assess C-AGI-01 again where your own policy forbids fixed algorithms.
- Where the Australian Information Security Manual, CNSSP 15 or CNSA 2.0 (2 sets of US rules on algorithms for national security systems) binds you, look again at what the report recommends on hybrid schemes, SLH-DSA and the stateful signatures.
- Where a gap rests on the exact words of a law named under "Laws read in translation", check the official text.
- Where the assistant read a document of the GRC Library in an older, fixed copy, have it read the current one.
- Where the report gives a cause for a failed download, look at that cause again. What rests on that source stays UNTESTED until it is read. Assess again what rests on a download that gave only a part or a summary.
- If your program cuts `SKILL.md` short, the assistant may not have seen all the rules. Look again at what the rest of the file asks, such as the steps of a change review.

The names of the items, the status words and the levels of severity do not change.

## Version 2.27.0, 2026-12-26

These notes are for anyone who used the privacy checklist of AuditThis, the file `plugin/auditthis/skills/auditthis/references/modules/privacy.md`, to assess a project. 32 of its 273 items said something wrong about a law: 23 of them in versions 2.7.0 to 2.26.3, and 9 (numbers 1, 4, 6, 10, 16, 21, 29, 30 and 31) in versions 2.21.8 to 2.26.3. In versions 2.7.0 to 2.21.7, items 4 and 21 had another error: they asked the rule of 1 place of every place that they named.

If you used the privacy checklist in any version from 2.7.0 to 2.26.3, assess again, with the checklist of version 2.27.0, each item below, unless its correction concerns only the law of a place or sector that does not cover your project. A report made without the privacy checklist is not touched by these corrections. Look again, too, at each gap in the report that names no law, and at each item marked NOT APPLICABLE only because no law that it names covers the project.

### The 32 corrections

1. **P-XBD-06, Kenya.** The item said that Kenya's rules on sending data abroad bind only once a further text exists. The conditions in sections 48 and 49 of Kenya's Data Protection Act bind now. For the purposes that regulations of 2021 list, such as health care and basic education, the data is processed in a data centre in Kenya or a copy is kept in one.
2. **P-VEN-11, requests from authorities.** The item said that the US health rule (HIPAA) requires an attestation, a signed statement, before some information on reproductive health care is given out, and that its current status was not established. A US court struck down that rule on 18 June 2025, so the attestation sets no duty. The item also asked every organization to refuse requests that do not bind it; only guidance for public cloud processors says so, and the item now asks it of processors.
3. **P-RIG-13, other people's data in an answer.** The item asked every project to remove it. In the UK, the exemption that the item cites does not cover data where the other person consented, or where giving it without consent is reasonable. The US health rule allows data to be withheld only on the grounds that it lists. The item now asks that such data be withheld where a law in scope requires it, and otherwise only as far as the law on the request allows.
4. **P-RIG-09, a copy of the data to take elsewhere.** The item said that only the EU and Quebec set a format for it. The UK sets the EU's format. Virginia, Colorado and the United Arab Emirates set forms of their own, and the item now gives them.
5. **P-RIG-12, fees.** The item took free answers as the rule everywhere, with each fee based on cost. Many laws allow a charge on a first request, within their own limits. The item also named Quebec alone for the regulator's leave to disregard a request; British Columbia and Alberta have that rule too.
6. **P-RIG-11, refusals.** The item called a review by someone independent good practice only. The US health rule requires it for some denials, when the person asks.
7. **P-RIG-14, sending the answer.** The item asked for a ban on unencrypted email. No text that was read bans it where the person asks for it. The item now accepts it where the person, told of the risk, asks for it and no law in scope requires encryption.
8. **P-RIG-17, people who have died.** The "Applies when" column of the item took in Malaysia. Malaysia's law gives no rights over the data of a person who has died.
9. **P-RIG-29, representatives and parents.** The item said that a reasonable belief of abuse or danger is enough to refuse them. The US health rule also asks for a professional judgment. The US education rule (FERPA) refuses a parent only on a court order, a statute or a binding document, or once the rights are the student's.
10. **P-RIG-06, a challenge to the data that stays unresolved.** The item said that only Canadian and US health rules have recipients told of it, and called it good practice elsewhere. The US education rule, like the US health rule, has those who receive the data later told of the challenge.
11. **P-NOT-03, data from someone else.** The item had New Zealand and Switzerland ask that people be told the source of the data. Both ask for the notice, and neither asks for the source in that notice.
12. **P-LAW-04, legitimate interests.** The item asked for the EU's assessment in 3 parts in Singapore too. Singapore asks for an assessment of likely adverse effects. For the UK, versions 2.21.8 to 2.26.3 called the assessment good practice; whether a law asks for it was not established.
13. **P-GOV-03, data protection officer in Egypt.** The item said that every organization must appoint one. The duty is on legal persons. A natural person is in charge personally.
14. **P-GOV-04, protection of the data protection officer.** The item gave each place that it named all the protections. Of the laws read, only the EU's gives them all. The item now says what each of the others gives.
15. **P-GOV-13, sanctions for staff.** The item asked for sanctions for significant breaches only. The US health rule asks for them for each failure to follow the policies, and never for a report that the law protects.
16. **P-SEC-11, activity logs.** The item said that no text it cites sets how long logs are kept. Prince Edward Island sets 10 years for its provincial health record and its drug system.
17. **P-SEC-12, promises of confidentiality.** The item gave Newfoundland and Labrador and Quebec the same duty, a written undertaking before access. In Newfoundland and Labrador, those who work for a health custodian take an oath or affirmation, and those who work for its information manager make a written agreement. In Quebec, those who carry out a mandate or a contract of services for health and social services bodies make a confidentiality agreement.
18. **P-BRE-02, when the clock starts after a breach.** The item gave 1 start for every law, the EU's. The US health rule and the US rule on safeguards at financial institutions count from the first day that the breach is known or, for health information, should have been known.
19. **P-BRE-04, telling people of a breach.** The item had people told only above a level of risk. Some laws have no such level, such as those of South Korea, South Africa and, for health custodians, Ontario. India's has none either, and it binds from 13 May 2027.
20. **P-BRE-08, review after a breach.** The item tied Quebec's measures to a serious breach. Quebec asks for them after every confidentiality incident.
21. **P-VEN-09, sale of a business.** The item said that only Quebec's law carries every element that the item asks for. The Canadian federal private sector Act (PIPEDA) carries them too, and the item did not name it.
22. **P-XBD-11, transfer tools held by the recipient.** The item asked for a check before each transfer, and for binding commitments with every tool. The texts that it cites ask for no check before each transfer and set no interval. Only a certification needs binding commitments. The item now asks for a check before the first use and, as good practice, again at set intervals.
23. **P-XBD-15, Switzerland.** The item had every contractual clause notified to the regulator. Standard clauses that the regulator approved, issued or recognized need no notice.
24. **P-EMP-14, secret monitoring of workers.** The item allowed it only where national law permits it in the cases that a code of practice of the International Labour Organization states. That code, a recommendation, has 2 separate grounds: national law, or reasonable suspicion of crime or other serious wrongdoing. A suspicion is not itself a law that allows monitoring, so the item now asks for the national law that allows each use.
25. **P-IA-02, content of an impact assessment.** The item gave the EU's 4 parts as the content for every law. Virginia and Colorado weigh benefits against risks. Ontario has its own list.
26. **P-IA-10, assessments filed in Nunavut.** The item covered every public body. Municipalities are outside the duty.
27. **P-ANO-08, register of anonymized data.** The item asked Quebec's content of Alberta's public bodies. Alberta asks for the description, the purposes and the techniques too, but in place of the protection measures and the dates it asks for a recorded assessment that nobody can be identified or re-identified from the data.
28. **P-PBD-06, privacy settings.** The item asked Quebec's rule, the highest level of confidentiality by default, of the Dubai International Financial Centre too. The Centre has a rule of its own. It asks that only the minimum needed be collected and that the person choose their privacy preferences on first use.
29. **P-CMP-01, complaint channel.** The item called publication of the channel good practice outside the texts that it named. Canadian and US texts ask for it too.
30. **P-CMP-03, the right to complain.** The item left Ontario, Nova Scotia, Newfoundland and Labrador and the US health rule out of its list of laws under which a refusal must state this right. It said that Canadian federal private sector guidance has people told only once they have complained; the Act itself asks for it in a refusal and in a notice of extension. British Columbia's Act asks for it in a notice of extension too. The item had Quebec ask for it only in a refusal; Quebec's Act on health and social services asks for it in the notice that a request was received too. The item called the rest good practice; a law in scope that it does not name, such as one of Alberta or Manitoba, is now opened first.
31. **P-IA-06, asking the authority first.** The item called it only good practice to hold high-risk processing while the authority is consulted. The laws of the EU, the UK, Switzerland and Kenya put the consultation before the processing. In Kenya, the processing may start after 60 days without an answer; the articles of the other 3 do not call silence an approval.
32. **P-BRE-06, breach deadlines in contracts with processors.** The item had the deadline run from the day that the processor knows of the breach. Under the US health rule, it runs from the first day that the processor knew of the breach, or would have known of it with due care.

### India

In 2.26.3, 33 items cited India's data protection Act or Rules, and 25 of them said nothing on when the text starts to bind. Most of the duties bind only from 13 May 2027, and each citation now has its day. Look again at each gap that rests only on an Indian duty that does not bind yet. Until the day on which it binds, mark the item, or that part of it, NOT APPLICABLE, with the day as the reason.

Versions 2.21.8 to 2.26.3 also said that the item on people who have died, P-RIG-17, covers public bodies in Saskatchewan and the Indian right to nominate a person. It covers neither, and the text no longer says so.

### Other changes

The release changes 152 items in all, many of them only to make the item narrower or clearer. The "Applies when" column of 42 items now covers more projects or can no longer be read to let one out, so look again at items marked NOT APPLICABLE, and at items marked DEMONSTRATED or REASONED for the part that is new.

P-ADM-03 now says that Australia's rules on automated decisions are in force for decisions made from 10 December 2026; assess it again where Australia's Privacy Act covers your project. The checklist now also says that the duties of Colorado's act of 2024 on automated decisions have run since 30 June 2026, and that an act of 2026 replaces it for decisions from 1 January 2027. A court order is reported to pause enforcement by the Attorney General; it ends no duty. For California, P-ADM-03, P-ADM-08, P-SEC-08 and P-IA-08 now give the dates on which notices, audit reports and assessments are due, the first on 1 January 2027. Assess these items, P-ADM-04, P-ADM-05, P-ADM-06 and P-ADM-07 again where those laws cover your project.

At least 17 more items gave the rule of 1 law to another, or left out a limit or an exception that a law sets, among them P-AI-01, P-CHI-03, P-EMP-03, P-GOV-11, P-GOV-16, P-LAW-07, P-LAW-11, P-MIN-08, P-NOT-05, P-RIG-21, P-RIG-32, P-RIG-33, P-SPE-08, P-TRK-02, P-VEN-03, P-XBD-03 and P-XBD-13. If your report has a gap or a status that rests on one of them, assess it again.

An active test now uses accounts and data made for the test; where one used real people's, tell the owner of the project. The companion file, `privacy-assessment.md`, no longer lists some patterns as gaps, such as an answer by unencrypted email that the person, told of the risk, asked for; look again at each gap that rests on a pattern no longer listed there. A finding marked REASONED or UNTESTED whose possible impact is Critical now also needs the record of risk to people; the old text named High only.

3 new rules for reading the items stand at the start of the checklist:

- A gap says that the item is not met, and it names the law in scope that sets the duty, or says that no law in scope does and that it is good practice.
- The laws, fees, exceptions and thresholds in an item are those that were read for it, so the assessor opens each law in scope.
- Where 1 law sets a minimum period for keeping data and another asks for its deletion, the data is kept for that period if the law on deletion allows for it, and then deleted; otherwise the owner of the project chooses.
