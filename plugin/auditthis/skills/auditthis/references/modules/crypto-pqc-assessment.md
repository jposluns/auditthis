# Cryptography and post-quantum readiness assessment companion

Read this companion only at the audit's Phase 3, alongside the Cryptography and post-quantum readiness module. It guides the assessor in requesting evidence, inspecting the project and recording the results of the module's items. It adds no items, status labels or severity scale. Item references in this companion omit the module's common C prefix. It makes no claim that following its guidance makes a project compliant, secure, lawful, or complete, and it does not advise on law.

## How the stop points are used

Use the scoping questions with the other workstreams at the planning prompt's Step 1 stop point or the audit's Phase 1 stop point. At Phase 2, list which module items apply, which do not apply and which are undetermined, and stop for confirmation. Request the evidence for Phase 3 at that stop point. If an artifact is missing at Phase 3, record the blocking condition, the check it prevents and who can supply the evidence. Use the same rule for material held outside the repository.

## Conduct for the assistant

Read code, configuration and supplied evidence without making changes. Never generate, request, print or store real key material. Keep scanner output only in redacted form and exclude matched values from the conversation, logs, findings, TODO entries, inventory and CBOM. Never weaken a configuration to test it, including by disabling TLS verification or introducing a classical-only or weaker fallback. A check or dry run changes nothing. The assessor reports the work to be done and the owner's team makes the changes. Advice about a live change states its actual effect and identifies the need for human authorization.

Use owner-supplied handshake and certificate evidence where available. The module lists no active test, and the method's exception for active tests covers only those the privacy module lists, so no contact with a network endpoint, including a handshake, certificate fetch or scan, runs under this module. This companion grants no authority to run an active test. Record a check that would need endpoint contact as not run and the item as UNTESTED where the evidence depends on it and supplied evidence does not establish it. In an outside-in review, use the public material and the person's own copy under the method's rules. Record internal controls and effective settings that cannot be seen as UNTESTED and identify who can supply them.

## Recording a status

Use the method's 5 labels with the module's recording rules. DEMONSTRATED cites the inspection or permitted check and its captured evidence for the specific fact shown. REASONED names the basis, its provenance as self-reported or third-party attested, and the confirming check. GAP states the unmet criterion and the evidence for it, with any severity rationale following the method. Where the legacy-use rule in section 2 of the module grades a verification-only legacy signature GAP, the finding's text also states the reader note that rule carries; this companion does not restate that note. UNTESTED names the observed blocker, the resolving check and who can perform it. Record the locations inspected and the unknown paths, peers, hops, effective builds or environments. NOT APPLICABLE requires evidence that the item's stated applicability condition is unmet, and is unavailable for items that always apply. Use UNTESTED for any unresolved applicability condition, including organizational or operational triggers beyond the inventory. Unparsed or unseen parts also receive NOT INVENTORIED in the inventory.

Follow the Consistency records below. A FINDING requires evidence of the condition and a confirmed rule cited for that item. This edition permits findings for exposed private keys or secrets and established continued use of an unrotated leaked key under the cited AIQT Guardrails rules, and for a home-made combiner of classical and post-quantum key material under the AIQT Guardrails cryptography rule KEX-03 cites, which the key-exchange wording SecureConfig and the GRC Library agreed applies to combiners. For FINDING once confirmed, record an evidenced shortfall as an assessment-policy GAP until the exact rule is confirmed. No GAP or FINDING rests on a GRC Library document alone: an item that cites one grades the adopter against the adopter's own policy or plan, or against a source the item also cites by register id, and the GRC Library document is cited only as a recommended source for the adopter to adopt or compare with, so no gap rests on a GRC Library document. Report a GRC Library recommendation that the adopter's own policy or plan does not adopt as a recommendation, never as a GAP. An informational result can accompany other outcomes where facts are established independently.

Give each finding one TODO entry with the item ID and location. Give each gap one recommendation. Group quantum-vulnerable inventory rows by system for migration planning and order them by the organization's phases, confidentiality lifetime, exposure and lead time. Send each NOT INVENTORIED entry to manual review. Exclude these visibility entries from the CycloneDX CBOM because they describe missing evidence rather than identifiable cryptography; NOT INVENTORIED is an inventory class, not a status label. Produce the CBOM when the plan records it as a deliverable.

## The cryptographic inventory in the report

Place the inventory beside the findings register as an output with no pass or fail result. Use 1 row per function and location. Identify the function as key establishment, signature or certificate, traffic encryption, key wrapping or public-key encryption, or hash or MAC. Record the path and line or endpoint and hop, the purpose, primitive or protocol, parameters, library or provider and version, the deployed build where known, peers, owner and migration dependencies. Identify the evidence as configured, enabled by default, or shown by supplied handshake evidence where the function is negotiated. For a signature, cite the artifact inspected.

Assign 1 inventory class per function and location. Use WEAK for weak uses assessed under section 2, for home-made schemes and for home-made combiners assessed under WK-05 or KEX-03, and QUANTUM-VULNERABLE for sound classical public-key uses in the transition list. Use HYBRID OFFERED or POST-QUANTUM OFFERED when configured or default settings establish capability. Use HYBRID NEGOTIATED or POST-QUANTUM NEGOTIATED only when supplied session evidence establishes use under KEX-01, KEX-02 or VPN-02. Use POST-QUANTUM WRAPPING or HYBRID WRAPPING for an evidenced published profile and implementation used for storage. Record unresolved profiles as UNTESTED and route home-made combiners to WK-05 for signatures or KEX-03 for key material. Use POST-QUANTUM SIGNED or HYBRID SIGNED when the artifact shows a published profile using ML-DSA, SLH-DSA, LMS, HSS, XMSS, XMSS multi-tree or a published hybrid signature. Record the observed algorithm and validation result separately. Use SIG-04 for verifier readiness, SIG-06 for state management and WK-05 for home-made signature schemes or combiners. Use SYMMETRIC OR HASH for sound ciphers, hashes and MACs, including AES key wrapping, collision-resistant release digests and MAC-based tokens, except a use at the 112-bit level that WK-05 grades GAP or UNTESTED, which takes the class WEAK as below. Record the key or output size. NIST IR 8547 section 4.1.3 states that NIST's few 112-bit symmetric standards will be disallowed in 2030, and "NIST SP 800-57 Part 1 Rev. 5" Table 4 projects 112-bit protection as acceptable through 2030. A symmetric use at that level, three-key TDEA and its key wrapping included, is graded under WK-05 by the 112-bit rule in section 2 of the module: a use that rule grades GAP or UNTESTED takes the class WEAK, noting the 2030 date, until it is resolved, and a use it grades INFO takes the class SYMMETRIC OR HASH, noted for migration planning. Use NOT INVENTORIED for unseen or unparsed locations.

Trace each TLS hop, including connections behind proxies, load balancers, CDNs and managed terminators. Give each accepted fallback and TLS 1.2 path its own row, classified by the effective suite. Use QUANTUM-VULNERABLE for in-floor classical public-key exchange, WEAK for below-floor uses, and SYMMETRIC OR HASH for sound symmetric PSK-only paths. Record certificate signature algorithms separately when certificates are used. Separate resumed 1-RTT traffic and early data. For 1-RTT record the fresh exchange where used and its demonstrated class, plus PSK provenance. For early data and PSK-only resumption, record POST-QUANTUM PSK or HYBRID PSK if the earlier negotiated exchange and PSK lineage are shown, QUANTUM-VULNERABLE for an evidenced in-floor classical origin, WEAK for a below-floor origin, or SYMMETRIC OR HASH for a sound externally provisioned PSK. Use UNTESTED for unresolved provenance or effective modes. A fresh exchange in a resumed handshake does not protect that handshake's early data.

## 1. Inventory (INV)

Scoping asks where cryptography runs, who owns it, which data it protects and how long that data must remain confidential. Request the key lifecycle register, the data classification mapping, the deployment topology, dependency manifests and lock files, provenance records, and the product and version information for HSMs, KMS and managed services. Ask for vendor evidence of ML-KEM or ML-DSA availability and plans where those services are in use. The GRC Library documents for the inventory and classification checks are cited as a whole, with no section identified. Grade INV-01 against the adopter's own policy, INV-05 against it and the cited AIQT rule, and INV-06 against the adopter's own policy or plan and the NIST IR 8547 exposure analysis; the GRC Library documents they cite are recommended sources for the adopter to adopt or compare with, and no gap under them rests on a GRC Library document.

Read the code, configuration and dependencies to build the assessment's inventory. Record any generated, vendored, minified or binary path that cannot be parsed, and any unseen templates, TLS terminators, service mesh, base image or host libraries, or cloud KMS. Where dependency provenance or vulnerability status cannot be established, name the missing evidence and record UNTESTED. A lock file identifies the version it records. Establish the deployed build separately when the check depends on it.

Ask for confidentiality periods, exposure, migration lead times and plans for re-wrapping, re-encrypting and restoring backups. A retention period records how long data is kept. Use the confidentiality period as the X of the timeline in NIST IR 8547 section 3, with the migration lead time as its Y, for the exposure analysis, and NIST IR 8547 section 4.1.2 for the harvest now, decrypt later risk to network key establishment. Include data carried under vulnerable key establishment and data or backups protected by vulnerable public-key encryption or wrapping. Traffic already recorded under classical key establishment remains exposed.

## 2. Weak primitives, currently unsound (WK)

Inspect MD5 and SHA-1 uses for reliance on collision resistance. Inspect pinning design before applying this criterion. Send SHA-1 signature generation to WK-02 and omit verification-only trust anchors from the weak-use checks. Record HMAC using MD5 or SHA-1 as MACs and use WK-01 for an evidenced shortfall of a cited local rule. Assess a TLS bypass by the effective peer identity checks. A configured trust anchor or pin may preserve identity validation.

Check RSA modulus sizes, DH and MQV parameters, current generation with ECDSA, EdDSA or finite-field DSA, and evidence of obsolete protocol versions or home-grown implementations. Include SSLv2. Under WK-03, WK-04 and WK-05, grade a use that only processes already protected data, such as decryption, unwrapping or verification of an archived signature, by the legacy-use rule stated once in full in section 2 of the module, which this companion does not restate: record the grade that rule gives, its INFO as I with the row, or rows, the rule names recorded, and its GAP as G with F unconfirmed. The 112-bit rule in section 2 of the module alone grades a symmetric use at the 112-bit level, legacy processing included. Use the weak-primitives checks for below-floor protection of new stored data as well as network key establishment or active signing. Include hand-written ML-KEM and home-made signature combiners in the home-grown implementation review. Use supplied evidence, reviewed offline, for certificate and protocol details.

## 3. Quantum-vulnerable, currently sound (QV)

Use NIST IR 8547 section 4.1.2 Table 4 for classical DH, MQV and RSA key establishment at 112 bits of classical strength or more. Use section 4.1.1 Table 2 for RSA and ECDSA signatures at 112 bits or more and EdDSA at 128 bits or more. Record separate signature uses for certificates, code and Git signing, SSH and tokens. This is an INFO inventory for migration. Under IR 8547, these uses are deprecated after 2030 and disallowed under NIST's standards and guidelines after 2035. Application-specific guidance may recommend or require earlier key-establishment migration against harvest now, decrypt later.

Read backup and envelope-encryption designs for the public-key encryption or wrapping scheme actually used. Apply the section 2 routes below the strength floors. Use KEX-07 for evidenced post-quantum or hybrid wrapping, its profile and implementation. Record symmetric wrapping and transport as separate functions. Where the effective storage or backup scheme cannot be seen, record UNTESTED.

## 4. Key exchange and post-quantum parameters (KEX)

Inspect the configured groups and the effective builds and defaults for TLS and SSH servers and clients. Record an evidenced offer as capability under KEX-01 even if the peer or negotiation remains untested. KEX-02 annotates that same row with its profile and deployability evidence. NIST IR 8547 section 4.1.2 lets the key-establishment schemes its Table 4 lists stay in use during migration, within the limits the module's key-exchange introduction states. Record a classical-only offer on a stack that supports an approved option as the key-exchange grading rule stated once in full in the module's section 4 introduction grades a classical-only configuration, with the hybrid recommendation; this companion does not restate that rule. Record NOT APPLICABLE when the stack is shown to lack support and UNTESTED when support cannot be established. Recommend hybrid under the agreed key-exchange wording and record pure ML-KEM as an approved option. For pure ML-KEM establish the protocol profile and the implementation and peer support before crediting deployability.

Record an evidenced home-made combiner of classical and post-quantum key material as a FINDING under KEX-03's cited rule, AIQT seccry, as the agreed key-exchange wording applies it. Identify standardized profiles in TLS and other protocols before classifying their implementations. The generic composite technique for key establishment that NIST IR 8547 section 3.2.1 says NIST currently allows, implemented as described there, is not a home-made combiner. Record an unknown profile as UNTESTED. Check TLS 1.3 support where the adopter's own plan or policy sets the TLS 1.3 hybrid groups as an inbound or outbound path's migration path: before the date or phase that plan or policy sets, record missing support as INFO, and record a GAP only once that date or phase is reached. Record KEX-04 as NOT APPLICABLE where evidence shows no such plan or policy. For forward secrecy, inspect static RSA and DH suites and TLS 1.3 PSK-only resumption, and record a sound external PSK-only mode as INFO noting that it lacks forward secrecy. Classical ephemeral exchange can provide forward secrecy. Assess signatures, stored data and previously captured traffic separately.

Read the actual parameter sets against NIST FIPS 203, 204 and 205 and record their names as the standards give them. Apply a library baseline or higher tier only when its ruling and applicability can be cited. For IKEv2 and IPsec, QUIC, DTLS, HPKE, JWE, CMS and managed envelope encryption, record the actual key-establishment or wrapping profile. Mark missing managed-service evidence UNTESTED.

## 5. Tunnels and VPNs (VPN)

For plain WireGuard, request redacted evidence that the same 256-bit pre-shared key is in effect on both peers, how it was generated or derived and distributed without quantum-vulnerable key exchange, and how its confidentiality is maintained. Record only presence and provenance. WireGuard's known limitations describe the extra secrecy this can provide. It depends on the PSK remaining confidential, covers tunnel secrecy only and leaves peer authentication classical. Earlier traffic is outside the protection of a newly set PSK. Later disclosure of a static PSK can expose recorded sessions to an adversary able to break the classical components. Plain WireGuard with a currently sound classical key exchange is not defective for lacking a PSK: record an absent PSK as INFO with a recommendation, and as a GAP only where the adopter's own policy or plan requires this protection. Record missing owner or peer evidence as UNTESTED.

For Tailscale, use the version 1.106.3 changelog for the hybrid capability of supported peers. Record version eligibility as context. Require evidence of effective enablement on both peers and the control plane for HYBRID OFFERED. For HYBRID NEGOTIATED, establish peer support, control-plane permission and actual session use. Classify authentication separately from tunnel key establishment. Send any client version with an unresolved vulnerability status to the dependency check. Unknown rollout, settings or negotiation stay UNTESTED.

## 6. Signatures, certificates, releases and timelines (SIG)

Request records of signature uses, served, pinned or trusted chains, verifier versions, trust-root rollover and mixed-version verification. Inspect supplied chains offline. Check the verification lifetime of firmware, secure-boot, pinned device and root CA keys. Report hybrid signatures as the GRC Library's recommendation in the report's context, not as a criterion of SIG-04, and record pure ML-DSA, SLH-DSA under NIST FIPS 205 and LMS, HSS, XMSS and XMSS multi-tree under NIST SP 800-208 as approved options. Document the profile seen in the artifact and record validation and verifier readiness separately.

Validate a release signature against the intended artifact and a trusted release key or check a collision-resistant digest bound to the artifact and delivered through an authenticated channel. Record the channel authentication actually shown and keep the digest in the inventory. Route weak uses to section 2. Ask for evidence of protection against state reuse across replicas, restores and snapshots for LMS, HSS, XMSS or XMSS multi-tree. Use NIST SP 800-208 as the basis for checking state management. Confirm its exact hardware-module clause before applying a hardware-specific criterion.

Use NIST IR 8547 section 4 for the NIST transition and the attributed US federal TLS 1.3 milestone. Use EO 14412 and OMB Memorandum 26-15 for the other federal context. Canada Cyber Centre ITSM.40.001, dated 23 June 2025, gives Canadian federal departments initial plans by April 2026, high-priority systems by end of 2031 and remaining systems by end of 2035. The UK NCSC timelines give discovery, assessment and an initial plan by 2028, highest-priority migration by 2031 and completion by 2035. The EU roadmap version 1.1 gives first steps and national roadmaps by 31 December 2026, high-risk uses by 31 December 2030, medium-risk uses by 31 December 2035 and low-risk uses as far as feasible. Record milestones as context and establish whether they apply to the particular adopter. Assess the organization's plan by its phases and order.

EO 14412, OMB Memorandum 26-15 and the EU roadmap version 1.1 are not register entries, so TL-01 does not cite them. EO 14412 and the EU roadmap are cited here as information only and support no item; section 4 and the KEX-01 record use the OMB Memorandum 26-15 deadline, which NIST IR 8547 section 4.1.2 reports, in grading a classical-only configuration. The Canada Cyber Centre roadmap and the UK NCSC timelines are cited by TL-01 through their register entries, `cccs-itsm-40-001` and `ncsc-pqc-timelines`.

## 7. Governance (GOV)

Request the adopter's own policy, the ordered phases, named owners and the approval and consultation records. The GRC Library recommends ordered migration phases, CISO approval of the plan, CIO consultation and an annual CISO review; report these as recommendations. Grade the plan and its review against the adopter's own policy: a GAP is a shortfall from what that policy requires, never the absence of a GRC Library recommendation the policy does not adopt. The GRC Library encryption policy is cited as the recommended source of these recommendations, never as a duty of the adopter, so no gap under GOV-01, GOV-02 or GOV-03 rests on that policy, which is cited as a whole. The GRC Library also recommends an exception process with documented risk acceptance; request the adopter's own exception process and its deviation records with risk acceptance and expiry, grade them against that policy, and report the recommendation where the policy sets no such process. Request the last review and milestone report. Mark missing evidence UNTESTED.

## 8. Crypto-agility (AGI)

Inspect fixed algorithms, parameters, keys and implementations and their documented replacement paths. Where there is pinning, obtain the pinning-point list. Request the adopter's own policy. AGI-01 to AGI-04 cite GRC Library documents as a whole, as recommended sources for the adopter to adopt or compare with: grade each against the adopter's own policy, record an evidenced shortfall from that policy as a GAP, and record as INFO with a recommendation what the policy does not require; no gap under them rests on a GRC Library document. Preserve controls such as allowlists and downgrade defenses. Inventory fallback once by effective algorithm and strength, using QV-01 for sound classical public-key exchange and section 2 below the floors. Record library-default fallback as INFO, documented or not, noting which, and a project-added undocumented classical-only fallback as a GAP where the adopter's own policy requires fallback to be documented, and as INFO with a recommendation otherwise.

Request rotation, interoperability, rollback and downgrade test records. Review relevant buffers, schemas, headers, cookies, certificates, tokens and packet limits before or during migration planning. Compare sizes with NIST FIPS 203, 204 and 205. Inspect evidence for fragmentation, multi-packet handshakes, middleboxes and constrained peers. Record an observed shortfall as a recommendation gap under assessment policy and unavailable effective settings or test records as UNTESTED.

## 9. Key management (KEY)

Read the repository and available history, configuration, logs, images and artifacts for private keys and secrets. Use only redacted scan evidence with path, line, rule and commit as available. Confirm the nature of the material before recording a finding. Request key lifecycle records and the usage map. For known leakage, establish continued use and lack of rotation before recording a finding. Effective retirement establishes discontinued use. Unresolved evidence yields UNTESTED.

Request the adopter's own key management, escrow and classification policies. Grade KEY-02 and KEY-06 against those policies and their cited AIQT rules, and KEY-04 against the adopter's own escrow procedure or policy; the GRC Library documents they cite are recommended sources for the adopter to adopt or compare with, and no gap under them rests on a GRC Library document. Request escrow and recovery records where escrow is used. Read inventory classification and deployed controls for protection in transit and at rest, and record separately any public-key wrapping of symmetric data keys. Read token code and configuration for entropy, scope, expiry and invalidation. Use supplied issuance and revocation evidence for runtime behavior and route signatures and MAC-based tokens by their actual algorithms. Record digital-asset custody as INFO, comparing it with the GRC Library draft custody standard, whose controls are reported as recommendations, never as a gap. The GRC Library key operations procedure, escrow procedure and classification standard are cited as a whole, with no section identified.

Review any in-scope operation, including signing using imported keys, against its mode's criteria. Trace random generation and unpredictable values to secure random input. Evaluate key derivation or establishment on its own criteria. Check nonce and IV uniqueness where required, including a counter design where used. Check authenticated encryption or sound composition, exclude ECB for data encryption, and check for dedicated password hashing. Apply assessment policy to observed shortfalls.

## Candidates and open questions

Candidates that have no citable basis include NSA CNSA 2.0, NIST CSWP 39, NIST FIPS 206, the 2023 joint quantum-readiness factsheet, the SSH hybrid specification, the PCI DSS cryptography inventory provision, ETSI TR 103 619 and the ISO information-security cryptography control.

The open questions are these. The GRC Library documents are cited as a whole, because no section within them is identified. No citable GRC Library parameter baseline or tier applicability is identified. SecureConfig's guide locators have no final checklist or verification locators. No exact current-use rule is confirmed for the assessment-policy checks, so an evidenced shortfall under them is a GAP under assessment policy. KEX-06 records the parameter sets under all 3 cited standards. No SecureConfig WireGuard guide is confirmed to exist at the commit the register entry `secureconfig` pins.

## Consistency records

Each entry gives the item outcomes, rule basis, missing-evidence outcome and output route. For all criteria that can be met, use D for a demonstrated result or R for a reasoned result, according to the evidence. F means FINDING under a confirmed rule cited for the item. F unconfirmed means that no finding rule is confirmed for the item, so an evidenced shortfall is recorded as G under assessment policy until such a rule is confirmed. G means GAP, I means INFO, U means UNTESTED and NA means NOT APPLICABLE where the applicability condition is shown to be false. Only F exports a TODO. NI, used only in output routes, names the NOT INVENTORIED inventory class, which is not an outcome. REC is a recommendation, MIG is migration planning, MAN is manual review, CBOM is an inventory record and CTX is report context. Export each function and location once, even when multiple items inform it.

INV-01. Outcomes: D, R, G under the adopter's own policy, I, U. Basis: the adopter's own policy; the GRC Library key lifecycle framework, key operations procedure and encryption policy are cited as a whole, as recommended sources for an inventory registered in a key lifecycle register, never as the basis of a G; CycloneDX CBOM gives the inventory format only; I where the adopter's own policy sets no such requirement. Without evidence: U. Output: REC, CTX.

INV-02. Outcomes: I, U. Basis: Informational or inventory criterion. Without evidence: U, unparsed parts to INV-03. Output: CBOM.

INV-03. Outcomes: I, U. Basis: Inventory coverage record. Without evidence: U where the deployment topology needed to list unseen components is unavailable; each unparsed path or unseen component is an NI inventory entry. Output: MAN for NI.

INV-04. Outcomes: D, R, G, U, NA. Basis: AIQT secsup, AIQT secvln. Without evidence: U. Output: REC.

INV-05. Outcomes: D, R, G under the adopter's own policy or AIQT seccry, I, U. Basis: the adopter's own policy and AIQT seccry; the GRC Library data classification standard is cited as a whole, as a recommended source, never as the basis of a G; I where neither the adopter's own policy nor AIQT seccry sets such a requirement. Without evidence: U. Output: REC, CTX.

INV-06. Outcomes: D, R, G, U, NA. Basis: NIST IR 8547 section 3 (the X and Y timeline) and section 4.1.2 (harvest now, decrypt later), with the adopter's own policy or plan; a G rests on them, and the GRC Library data classification standard is cited as a whole, as a recommended source for recording confidentiality periods, never as the basis of a G. Without evidence: U. Output: REC.

INV-07. Outcomes: I, U, NA. Basis: Informational or inventory criterion. Without evidence: U. Output: CTX.

WK-01. Outcomes: D, R, G with F unconfirmed or under a cited local rule, U, NA. Basis: AIQT seccry (G under assessment policy until a current-use rule is confirmed). An applicable cited local rule supports a MAC gap. Without evidence: U. Output: REC, TODO once F, CBOM.

WK-02. Outcomes: D, R, G with F unconfirmed, U, NA. Basis: AIQT seccry (G under assessment policy until a current-use rule is confirmed). Without evidence: U where only endpoint contact would establish the fact. Output: REC, TODO once F, CBOM.

WK-03. Outcomes: D, R, G with F unconfirmed, I, U, NA. Basis: AIQT seccry (G under assessment policy until a current-use rule is confirmed); a use that only processes already protected data is graded by the legacy-use rule in section 2 of the module, its INFO recorded as I and its GAP as G with F unconfirmed. "NIST SP 800-57 Part 1 Rev. 5" Table 2 maps strength. NIST IR 8547 Tables 2 and 4 set transition floors. Without evidence: U where only endpoint contact would establish the fact. Output: REC, TODO once F, CBOM.

WK-04. Outcomes: D, R, G with F unconfirmed, I, U, NA. Basis: AIQT seccry (G under assessment policy until a current-use rule is confirmed), IR 8547 Table 4 (floor only); a use that only processes already protected data is graded by the legacy-use rule in section 2 of the module, its INFO recorded as I and its GAP as G with F unconfirmed. Without evidence: U. Output: REC, TODO once F, CBOM.

WK-05. Outcomes: D, R, G with F unconfirmed, I, U. Basis: AIQT seccry (G under assessment policy until a current-use rule is confirmed), for home-grown schemes other than the key-establishment combiners KEX-03 covers and for primitives unsound today; a use of such a primitive that only processes already protected data, except a symmetric use at the 112-bit level, is graded by the legacy-use rule in section 2 of the module, its INFO recorded as I and its GAP as G with F unconfirmed. Grade a symmetric use at the 112-bit level by the 112-bit rule in section 2 of the module, on "NIST SP 800-131A Rev. 2" (sections 1.1 to 1.2.3 and Tables 1, 3, 6, 7, 8 and 9), "NIST SP 800-57 Part 1 Rev. 5" (Table 2 footnote 68, section 5.6.3 Table 4, section 5.6.4 and the glossary) and NIST IR 8547 section 4.1.3; record that rule's GAP as G with F unconfirmed, its INFO as I and its UNTESTED as U. Without evidence, outside that rule: U. Output: REC, TODO once F, CBOM (for that rule, WEAK for G and U, SYMMETRIC OR HASH for I).

WK-06. Outcomes: D, R, G with F unconfirmed, U, NA. Basis: AIQT seccry (G under assessment policy until a project-facing verification rule is confirmed). Without evidence: U. Output: REC, TODO once F.

WK-07. Outcomes: D, R, G with F unconfirmed, U, NA. Basis: AIQT seccry (G under assessment policy until a current-use rule is confirmed). Without evidence: U where only endpoint contact would establish the fact. Output: REC, TODO once F, CBOM.

WK-08. Outcomes: D, R, G with F unconfirmed, U, NA. Basis: AIQT seccry (G under assessment policy until a current-use rule is confirmed), IR 8547 Table 2 (floors only). Without evidence: U where only endpoint contact would establish the fact. Output: REC, TODO once F, CBOM.

QV-01. Outcomes: I, U, NA. Basis: Informational or inventory criterion. Without evidence: U. Output: MIG, CBOM.

QV-02. Outcomes: I, U, NA. Basis: Informational or inventory criterion. Without evidence: U. Output: MIG, CBOM.

QV-03. Outcomes: I, U, NA. Basis: Informational or inventory criterion. Without evidence: U (data held elsewhere). Output: MIG, CBOM.

KEX-01. Outcomes: D, R, I, G as the module's section 4 introduction grades a classical-only configuration, U, NA. Basis: the agreed key-exchange wording (hybrid recommended, pure ML-KEM an approved option) carried by the SecureConfig guidance; a G and an I are as the key-exchange grading rule in the module's section 4 introduction sets them, which this companion does not restate. Without evidence: U for the unresolved fact. Output: REC, CBOM for TLS and SSH offers and negotiations.

KEX-02. Outcomes: I, U, NA. Basis: Informational or inventory criterion. Without evidence: U. Output: CBOM.

KEX-03. Outcomes: D, R, F, U, NA. Basis: the agreed key-exchange wording, under which a home-made combiner of classical and post-quantum key material is a finding, recorded under AIQT seccry (no home-grown schemes); seccry is confirmed for this item only through that wording. NIST SP 800-227 informs the profile review; the composite technique of NIST IR 8547 section 3.2.1, implemented as described, is not home-made. Without evidence: U. Output: TODO, CBOM (WEAK).

KEX-04. Outcomes: D, R, G once the plan's date or phase is reached, I before it, U, NA. Basis: IETF RFC 10024 and the adopter's own migration plan or policy; NIST IR 8547 section 4 for the US federal milestone as context. Without evidence: U for unknown path or version support. Output: REC, CTX.

KEX-05. Outcomes: D, R, G, I, U, NA. Basis: AIQT seccry (G under assessment policy until a forward-secrecy rule is confirmed); a sound external PSK-only mode is I. Without evidence: U. Output: REC.

KEX-06. Outcomes: I, U, NA. Basis: Informational or inventory criterion. Without evidence: U. Output: CBOM.

KEX-07. Outcomes: I, U, NA. Basis: Informational or inventory criterion. Without evidence: U (managed services). Output: CBOM.

VPN-01. Outcomes: D, R, I, G under the adopter's own policy or plan, U, NA. Basis: WireGuard known limitations and SecureConfig guidance, whose WireGuard guide is not confirmed to exist at the pinned commit; a G rests on the adopter's own policy or plan. Without evidence: U (owner evidence). Output: REC.

VPN-02. Outcomes: I, U, NA. Basis: Informational or inventory criterion. Without evidence: U. Output: CTX, CBOM.

SIG-01. Outcomes: I, U, NA. Basis: Informational or inventory criterion. Without evidence: U. Output: CTX.

SIG-02. Outcomes: I, U, NA. Basis: Informational or inventory criterion. Without evidence: U. Output: CBOM.

SIG-03. Outcomes: D, R, G, U, NA. Basis: AIQT secpub. Without evidence: U. Output: REC, CBOM for the release digest.

SIG-04. Outcomes: I, U, NA. Basis: Informational or inventory criterion. Without evidence: U. Output: CBOM.

SIG-05. Outcomes: I, U, NA. Basis: Informational or inventory criterion. Without evidence: U. Output: CTX.

SIG-06. Outcomes: D, R, G, U, NA. Basis: NIST SP 800-208. Without evidence: U. Output: REC.

TL-01. Outcomes: I, U. Basis: Informational or inventory criterion. Without evidence: U. Output: CTX.

GOV-01. Outcomes: D, R, G under the adopter's own policy, I, U. Basis: the adopter's own policy; the GRC Library encryption policy, cited as a whole, recommends ordered phases, CISO approval and CIO consultation; I where the adopter's own policy sets no such requirement. Without evidence: U. Output: REC, CTX.

GOV-02. Outcomes: D, R, G under the adopter's own policy, I, U, NA. Basis: the adopter's own policy; the GRC Library encryption policy, cited as a whole, recommends an exception process with documented risk acceptance; I where the adopter's own policy sets no such requirement. Without evidence: U. Output: REC, CTX.

GOV-03. Outcomes: D, R, G under the adopter's own policy, I, U. Basis: the adopter's own policy; the GRC Library encryption policy, cited as a whole, recommends an annual CISO review; I where the adopter's own policy sets no such requirement. Without evidence: U. Output: REC, CTX.

AGI-01. Outcomes: D, R, G under the adopter's own policy, I, U. Basis: the adopter's own policy; the GRC Library encryption policy and key lifecycle framework are cited as a whole, as recommended sources, never as the basis of a G; I where the adopter's own policy sets no such requirement. Without evidence: U. Output: REC, CTX.

AGI-02. Outcomes: D, R, G under the adopter's own policy, I, U, NA. Basis: the adopter's own policy; the GRC Library key lifecycle framework is cited as a whole, as a recommended source, never as the basis of a G; I where the adopter's own policy sets no such requirement. Without evidence: U. Output: REC, CTX.

AGI-03. Outcomes: D, R, G under the adopter's own policy, I, U, NA. Basis: the adopter's own policy for defined negotiation and fallback; AIQT seccry through the section 2 routes for below-floor fallback; the GRC Library encryption policy is cited as a whole, as a recommended source, never as the basis of a G; I where the adopter's own policy sets no such requirement and for library-default fallback. Without evidence: U. Output: REC, CBOM for evidenced fallback and MIG for sound classical public-key fallback via QV-01.

AGI-04. Outcomes: D, R, G under the adopter's own policy, I, U. Basis: the adopter's own policy; the GRC Library key operations procedure is cited as a whole, as a recommended source, never as the basis of a G; I where the adopter's own policy sets no such requirement. Without evidence: U. Output: REC, CTX.

AGI-05. Outcomes: D, R, G, U, NA. Basis: assessment policy, NIST FIPS 203, 204, 205 (sizes). Without evidence: U. Output: REC.

KEY-01. Outcomes: D, R, F, U. Basis: AIQT secsec, AIQT seckey. Without evidence: U (external logs, artifacts, missing history). Output: TODO.

KEY-02. Outcomes: D, R, G under the adopter's own policy or AIQT seckey, I, U. Basis: the adopter's own key management policy and AIQT seckey; the GRC Library key operations procedure and lifecycle framework are cited as a whole, as recommended sources, never as the basis of a G; I where neither the adopter's own policy nor AIQT seckey sets such a requirement. Without evidence: U. Output: REC, CTX.

KEY-03. Outcomes: D, R, F, U, NA. Basis: AIQT secrot. Without evidence: U if leakage, continued use or lack of rotation is unresolved. Output: TODO.

KEY-04. Outcomes: D, R, G under the adopter's own policy or procedure, I, U, NA. Basis: the adopter's own escrow procedure or policy; the GRC Library key escrow procedure is cited as a whole, as a recommended source, never as the basis of a G; I where the adopter's own policy or procedure sets no such requirement. Without evidence: U. Output: REC, CTX.

KEY-05. Outcomes: D, R, G, U, NA. Basis: AIQT sectok. Without evidence: U. Output: REC, CBOM for token MACs.

KEY-06. Outcomes: D, R, G under the adopter's own policy or AIQT seccry, I, U. Basis: the adopter's own policy and AIQT seccry; the GRC Library data classification standard is cited as a whole, as a recommended source, never as the basis of a G; I where neither the adopter's own policy nor AIQT seccry sets such a requirement. Without evidence: U. Output: REC, CTX.

KEY-07. Outcomes: I, U, NA. Basis: Informational or inventory criterion; the GRC Library draft custody standard is cited as a recommended source to compare with, never as the basis of a G. Without evidence: U. Output: CTX.

KEY-08. Outcomes: D, R, G with F unconfirmed, U, NA. Basis: AIQT seccry (G under assessment policy until a current-use rule is confirmed). Without evidence: U. Output: REC, TODO once F.
