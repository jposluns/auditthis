# Release notes

The newest release comes first. Releases older than 2.27.0 have no notes here.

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
