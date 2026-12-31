#!/usr/bin/env python3
"""validate_report.py: check a report emitted as 1 JSON document against report-schema.json, and a
records file against records-schema.json.

The method at https://auditthis.ai/METHOD.md defines the report (section 10), the status labels
(section 4), supplied documents and provenance (section 5), the severity scale (section 6) and the
change review (section 13); the audit prompt (https://auditthis.ai/prompts/audit.md) states the
report's sections in Phase 4. The JSON form of the report is optional in every mode; it adds no
status label, no severity level and no second register, and neither a report, a records file nor a
validation result makes a project compliant, secure, or complete. This tool reads each schema as
data and holds in code the rules the schema's field tables cannot carry. Standard library only.
This tool writes no file; its recorded cases live in a separate test file that is not shipped with
it.

Usage:
  validate_report.py REPORT [--schema PATH]
      Check the JSON document at REPORT. The schema defaults to report-schema.json beside this
      file, where the 2 ship side by side.
  validate_report.py --check-method [--schema PATH] [--method PATH] [--audit-prompt PATH]
      Extract the status labels (method section 4), the severity scale (section 6), the provenance
      labels (section 5), the run states and the coverage states (the audit prompt's Phase 4,
      items 1 and 4) with pinned patterns, and compare each list with the schema's enums. A pattern
      that finds nothing is an input error, so a reworded method fails closed rather than passing
      unchecked; a list that differs from the schema is a finding.
  validate_report.py --records FILE [--records-schema PATH] [--schema PATH] [--previous FILE]
      With - as FILE, read the text from standard input, so that it can be checked before it is written.
      Check the records file at FILE against the records schema, which defaults to
      records-schema.json beside this file, and check each report json it holds against the report
      schema. With --previous, also check that FILE keeps every run of the earlier records file
      at --previous unchanged, with the same target and relationship. 2 differences of the target are
      accepted, as the method's section 10 asks for them ("The address in the target"): an address without
      its sign-in part, and an address put before the earlier identifier, which then stands in brackets.
      The option does not know whether the address is the project's. A target whose address holds a
      password is refused with --previous, and named in a warn line without it, because an older file may
      hold one. It finds common forms of a password, not every form. It does not see
      one with a slash or a space in it, a token alone as the user name, one in a query or elsewhere in the text, and, in
      an address with no scheme, one with no path after the host, one after a user name that holds an @, one before a
      host that is only v and digits, where the user name holds a dot, and one before sha, digits and a colon.
      --previous also refuses some clean addresses with an @ in the path: behind a port or a host without a dot, not
      right after a slash, or before a word other than a version. For an address put before the earlier identifier, 1 word with a colon counts as an address. Where the first run that
      differs is a change review run in both files under the same run ID, the finding says that 2
      change reviews were given the same records file: change reviews that run in parallel do not
      share a records file (the method's section 10). A new file that the method's
      section 10 gives in place of a supplied one, with text of a form --records refuses redacted
      in its target or an earlier run, differs from that file by design: check it without
      --previous.
  validate_report.py --records-folder DIR [--records-schema PATH] [--schema PATH]
      List the records files in DIR, the folder .auditthis at a project's root (the method's
      section 10, "The records folder"), newest name first, say which of them a re-audit can use (each
      that holds an audit or a re-audit run) and print a name for a new file that nothing in the
      folder has. For each target that the files hold, print its name and identifier, its files and
      the highest finding ID of the form F-001 that stands anywhere in them, with the number after it.
      The option does not know the project at hand: whoever reads the list compares each target with it. It opens only a regular file whose name has the form
      records-YYYY-MM-DDTHH-MM-SSZ-xxxx.json, with 4 characters of 0 to 9 and a to f, and checks it as
      --records does. A file with such a name that is a link, cannot be read, is of a newer version or
      fails the check is a finding. A file whose only findings are the secret-pattern refusals stays
      in the list and is marked: a run that takes it gives a new file with that text redacted. Any
      other name is printed and never opened; .gitignore, which the method's rules put there, is not
      printed either. The option reads, and creates nothing.
  validate_report.py --check-records-schema [--records-schema PATH] [--schema PATH] [--method PATH]
      Check the records schema itself: every reference it makes to the report schema, written
      report-schema.json#enums.NAME or report-schema.json#OBJECT, resolves in the report schema;
      it names each reference this tool's records rules rest on; it copies no enum of the report
      schema; and its run kinds and artefact kinds equal the 2 lists extracted with pinned patterns
      from the method's section 10, from the sentences "Each run in a records file is 1 of these
      kinds: A, B, C." and "Each artefact a run holds is 1 of these kinds: A, B, C.". A pattern
      that finds nothing is an input error.

What a valid report holds, from the passages above: exactly 1 status label per finding; severity,
with its rationale, on GAP findings only; "potential impact if confirmed" only on a REASONED or
UNTESTED finding, on the severity scale, never beside a severity; an UNTESTED finding's blocking
condition, resolving check and who can run it; evidence on every finding, or the finding labelled
unsourced; stable finding IDs of the form F-001 onwards (F-000 is refused), never repeated in the
document, and, in a change review only, provisional IDs of the form N-[slug]-[n] for its new
findings (schema_version 2, under the project owner's decision of 2026-11-17 that introduced
provisional IDs): the slug is the branch name lowercased, each run of characters
other than a-z and 0-9 replaced by 1 hyphen and leading and trailing hyphens removed, or local where
there is no branch, and n counts from 1 (N-feature-0 and N--1 are refused), each never repeated in
the document, in the finding IDs, the linked findings and the comparison alike; a report in any
other mode names a provisional ID only in a finding's provisional_id, beside the final ID of the
form F-001 onwards that an audit report assigns it, and only when the mode is audit; the run's state (complete, partial or incomplete) with its reason or scope unless
complete; a change review's scope line "partial: change review of [base] to [head]", exactly 1
line; the revisions assessed and the coverage rows (a state, a reason and 1 count per status
label), each required when the mode is audit and optional in the other modes, as the schema's
field meanings state; a comparison with an earlier run by finding ID; and, from validation and
re-audit, a finding's re-verification check and either the date of its re-check or the mark that
it was not re-checked, never both.
A field the schema does not name is refused, so the check fails closed on anything unknown.

What a valid records file holds, from the records schema's field meanings: its format version, 1
or 2, where only a file at 2 holds a provisional ID (in a change review run's report json, or in a
finding's provisional_id) or a run's provisional_ids, the target, the user's relationship to it, and at least 1 run, oldest first; each run's ID of the form
R-001 onwards, higher than the ID of the run before it; the run kind, the method version and the
UTC date and time written; a run state on every kind but plan, with its reason or scope unless
complete; the revisions on an audit, re-audit or change review run; on an audit run, the earlier
plan run it executed or where its plan came from, exactly 1 of the 2; on a re-audit run, the
earlier audit or re-audit run it took as input, the finding IDs the owner named and the date the
owner gave; on an audit or re-audit run only, the provisional-to-final mapping of the findings a
change review first reported under provisional IDs, each provisional and each final ID named once,
and a provisional ID mapped in an earlier run keeping its final ID; and the artefacts of each
kind's set, each with its media type and a SHA-256 this tool computes again. A report json must
pass the report schema, with its mode matching the run kind and its method version and state equal
to the run's. Where report jsons are present, each named finding resolves in the register of the
run it re-audits, a finding ID new in a later report json is higher than every ID of an earlier
one, reading IDs of the form F-001 onwards only (a change review's provisional IDs take no place
in that order until a full report assigns each its final ID), and a run's mapping and the
provisional_id of its report json's findings agree, each way. The SHA-256 catches accidental corruption and truncation
only: anyone who holds the file can rewrite an artefact and its digest together.

The secret-pattern refusals of --records: every string in the records file, object keys included,
read after JSON decoding, is matched against a small fixed set of high-confidence patterns, and a
match is a finding that names the place and the pattern and never prints the matched text. The set
is private-key armour (5 dashes, BEGIN, any words, then PRIVATE KEY), an AWS access key ID (AKIA or
ASIA and 16 capital letters or digits), a GitHub token (the ghp, gho, ghu, ghs and ghr prefixes with
an underscore and 36 or more letters or digits, or github_pat with an underscore and 22 or more), a
Slack token (xoxb, xoxa, xoxp, xoxr or xoxs with a hyphen and 10 or more), a Stripe live secret or
restricted key (sk_live or rk_live with an underscore and 24 or more letters or digits) and a
Google API key (AIza and 35 more). This set is no secret scanner, and a records file that passes it
can still hold a secret. It does not catch: a password, a passphrase or a connection string with a
password in it; an AWS secret access key, which has no fixed prefix; a JSON Web Token, a bearer
token, a session cookie or a signed URL; a token of any provider or form outside the set, a test or
publishable key included; a private key whose armour is changed, cut, or written without its 5
dashes; a key or token encoded (base64, hexadecimal, percent-encoding), split across 2 strings or
joined at run time; and personal data of any kind.

Exit 0 when the report or the records file is valid, every extracted list matches, or
--records-folder can read every file with a records name (a folder that is missing or holds none
included); 1 when the
report or the records file violates its schema, --records-folder finds a file with a records name that
it cannot use, or --check-method or --check-records-schema finds a
mismatch, each finding printed as 1 "  FAIL  path: message" line; 2 on an input error: a file that
is missing, not UTF-8, not JSON or over the size cap (5242880 bytes), a JSON document nested deeper
than 64 levels or holding, in any string or key, a lone UTF-16 surrogate (U+D800 to U+DFFF, which a
JSON escape can write and UTF-8 cannot encode), a schema this tool cannot
load, a pattern of --check-method or --check-records-schema that finds nothing, a DIR of
--records-folder that is a link, is no folder, is not named .auditthis, cannot be read or stands in no
folder, or options that
name no mode or more than 1.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import secrets
import stat
import sys
from pathlib import Path

SIZE_CAP = 5242880
# The deepest nesting read: a valid report or records file nests far less, and a deeper document is an
# input error (exit 2), never a RecursionError.
MAX_DEPTH = 64
# A lone UTF-16 surrogate, which a JSON escape can write and UTF-8 cannot encode.
LONE_SURROGATE = re.compile(r"[\ud800-\udfff]")
# The version of the schema files this tool loads, not of the files they describe. This tool reads
# the report schema and the records schema shipped beside it, at schema_version 2 (the project
# owner's decision of 2026-11-17), and
# refuses a schema file at any other version, the earlier schema file at 1 included, because its
# rules in code are written for these tables. That this tool accepts versions 1 and 2 (the same
# decision) is
# said of the files the schemas describe, and this tool accepts both versions of those: a
# records file at records_schema_version 1 or 2 (RECORDS_FILE_VERSIONS below), with provisional
# IDs only at 2; and a report, which carries no version field, in the form of either version, since
# version 2 only adds the provisional ID of a change review and provisional_id, so a report valid
# at version 1 is valid at version 2.
SCHEMA_VERSION = 2
# F-001 onwards: 3 or more digits, not all 0, so F-000 (and F-0000) is refused.
FINDING_ID = re.compile(r"F-(?!0+$)[0-9]{3,}")
# A change review's provisional ID (the project owner's decision of 2026-11-17), N-[slug]-[n]: the
# slug is runs of a-z and 0-9 joined by
# single hyphens, with no leading or trailing hyphen (the branch name normalized, or local), and n
# counts from 1 with no leading 0, so N-feature-0, N--1, N-Feature-1 and N-feature-01 are refused.
PROVISIONAL_ID = re.compile(r"N-[a-z0-9]+(?:-[a-z0-9]+)*-[1-9][0-9]*")
PROVISIONAL_MODE = "change review"
METHOD_VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")
# No re.S: the scope is 1 line, so a value holding a line break is refused.
SCOPE_LINE = re.compile(r"partial: change review of .+ to .+")
ENUM_NAMES = ("status", "severity", "run_state", "coverage_state", "provenance", "mode")
# The field tables the schema must carry, exactly: each object's required and optional field names.
# The conditional rules (severity on GAP only, and the rest) live in validate() below, keyed on
# these names, so a schema whose tables differ is refused before any report is read.
FIELDS = {
    "report": (("method_version", "mode", "state", "findings"),
               ("state_reason", "scope", "revisions", "coverage", "comparison")),
    "revision": (("kind", "identifier"),
                 ("commit", "uncommitted_changes", "version_or_date", "observed_at")),
    "coverage": (("workstream", "state", "reason", "counts"), ()),
    "finding": (("id", "requirement", "component", "finding", "status"),
                ("reference", "evidence", "unsourced", "severity", "severity_rationale",
                 "potential_impact_if_confirmed", "blocking_condition", "resolving_check",
                 "who_can_run", "root_cause", "linked_findings", "likelihood", "impact",
                 "assumptions", "confidence", "owner", "remediation", "remediation_source",
                 "reverification_check", "checked_at", "not_rechecked", "provisional_id")),
    "evidence": (("detail",), ("provenance",)),
    "comparison": ((), ("new", "resolved", "still_open", "changed", "not_rechecked")),
}
REVISION_KINDS = {"repository": ("commit", "uncommitted_changes"),
                  "document": ("version_or_date",),
                  "live": ("observed_at",)}
UNTESTED_FIELDS = ("blocking_condition", "resolving_check", "who_can_run")

# The pinned extraction patterns of --check-method. Each is anchored on wording the schema rests
# on, so a change to that wording stops extraction (exit 2) or changes a list (a finding), and the
# schema cannot drift from the method silently.
STATUS_SECTION = re.compile(r"\n## 4\. Status labels\n(.*?)\n## ", re.S)
STATUS_LABEL = re.compile(r"^- ([A-Z][A-Z ]*[A-Z]): ", re.M)
SEVERITY_SCALE = re.compile(r"- Severity \(([^()]+)\) is assigned to GAP findings only")
PROVENANCE_LABELS = re.compile(r"Provenance is 1 of 2 labels\. ([A-Za-z -]+): [^.]+\. ([A-Za-z -]+): ")
RUN_STATES = re.compile(r"open with the run's state: ([a-z]+); ([a-z]+) \([^()]*\); or ([a-z]+) \(")
COVERAGE_STATES = re.compile(r"its state \(([^()]+)\), the reason, and the count of items under each status label")

# A date, or a UTC date and time to the minute or the second: the re-check date of a finding.
DATE_OR_UTC = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}(?:T[0-9]{2}:[0-9]{2}(?::[0-9]{2})?Z)?")
UTC_DATETIME = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}(?::[0-9]{2})?Z")

# The records file. Its field tables and enums must be exactly these, because the rules below are
# keyed on these names, so a records schema that differs is refused before any records file is read.
RECORDS_SCHEMA_VERSION = 2
# The records_schema_version values a records file may carry; provisional IDs only at 2 (the
# project owner's decision of 2026-11-17).
RECORDS_FILE_VERSIONS = (1, 2)
PROVISIONAL_SINCE = 2
RECORDS_ENUM_NAMES = ("relationship", "run_kind", "artefact_kind", "media_type")
RECORDS_FIELDS = {
    "records": (("records_schema_version", "target", "relationship", "runs"), ()),
    "target": (("name", "kind", "identifier"), ()),
    "run": (("run_id", "kind", "method_version", "written_at", "artefacts"),
            ("state", "state_reason", "revisions", "executes_plan", "plan_absent_reason",
             "reaudit_of", "named_findings", "owner_confirmed_at", "provisional_ids")),
    "artefact": (("kind", "media_type", "content", "sha256"), ()),
}
# R-001 onwards: 3 or more digits, not all 0, as the finding IDs.
RUN_ID = re.compile(r"R-(?!0+$)[0-9]{3,}")
SHA256_HEX = re.compile(r"[0-9a-f]{64}")
# Each run kind: the artefact kinds it holds exactly 1 of, then those it holds at most 1 of.
RUN_ARTEFACTS = {
    "plan": (("plan",), ()),
    "audit": (("report",), ("distribution version", "report json")),
    "re-audit": (("re-issued register",), ("report json",)),
    "review": (("review",), ("report json",)),
    "change review": (("change review report",), ("report json",)),
}
ARTEFACT_KINDS = ("plan", "report", "re-issued register", "review", "change review report",
                  "distribution version", "report json")
MEDIA_TYPES = ("text/markdown", "application/json")
JSON_ARTEFACT = "report json"
# The mode a report json must carry on each run kind: a re-audit re-issues an audit's register.
REPORT_MODE_OF_RUN = {"audit": "audit", "re-audit": "audit", "review": "review",
                      "change review": "change review"}
REVISION_RUNS = ("audit", "re-audit", "change review")
# The run kinds whose report is a full report, which assigns final IDs to provisional ones.
MAPPING_RUNS = ("audit", "re-audit")
# A reference from the records schema to the report schema, and those the records rules rest on.
REPORT_REFERENCE = re.compile(r"report-schema\.json#([a-z_]+(?:\.[a-z_]+)?)")
RECORDS_REFERENCES = ("enums.run_state", "report", "revision")
# The pinned extraction patterns of --check-records-schema, in the method's section 10.
SECTION_10 = re.compile(r"\n## 10\. The report and its recipients\n(.*?)(?:\n## |\Z)", re.S)
KIND_LIST = r"([a-z][a-z -]*(?:, [a-z][a-z -]*)*)"
RECORDS_RUN_KINDS = re.compile(r"Each run in a records file is 1 of these kinds: " + KIND_LIST + r"\.")
RECORDS_ARTEFACT_KINDS = re.compile(r"Each artefact a run holds is 1 of these kinds: " + KIND_LIST + r"\.")
# The secret-pattern refusals: a small fixed set of high-confidence patterns, whose gaps the module
# docstring lists. A finding names the pattern and the place, never the matched text.
SECRET_PATTERNS = (
    ("private key armour", re.compile(r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY(?: BLOCK)?-----")),
    ("AWS access key ID", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{22,})")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}")),
    ("Stripe live key", re.compile(r"\b[rs]k_live_[A-Za-z0-9]{24,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}(?![0-9A-Za-z_-])")),
)


# The records folder at a project's root and the names of the records files in it (the method's section
# 10): the UTC time with seconds, then 4 random characters, so 2 runs in 1 second get 2 names. It holds no
# colon, which a file name on Windows cannot hold.
RECORDS_FOLDER = ".auditthis"
RECORDS_NAME = re.compile(r"records-([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}-[0-9]{2}-[0-9]{2}Z)-[0-9a-f]{4}\.json")
RECORDS_NAME_TIME = "%Y-%m-%dT%H-%M-%SZ"
NAME_TRIES = 100
# A finding ID inside a text, such as a register in Markdown; over 18 digits it is no number that a run gave.
FINDING_IN_TEXT = re.compile(r"(?<![A-Za-z0-9-])F-([0-9]{3,18})(?![A-Za-z0-9])")
# A sign-in part of an address, which can hold a password: _shown() never prints it. Without a scheme it is
# known by its colon, so git@host stays, and so does a password that holds a slash or a space, or that
# stands in a query with no @ after it.
# _put_for_sign_in() reads each part between slashes and spaces that holds an @, once from its start, so that the time grows
# with the length of the text and not with its square. A limit on the length would leave a longer password unseen.
ADDRESS_PART = re.compile(r"(?<![^/\s])[^/\s]*@[^/\s]*")
NAME_AND_COLON = re.compile(r"(?<![^:@])[^:@]+:")
# The user name of the short form user@host:path, which may stay or go.
SHORT_USER = re.compile(r"(?<![^\s(])[^\s/:@(]+@(?=[^\s/:@]+:)")
# What may stand before an earlier identifier: 1 word in the form of an address, with no sign-in part behind ://. A drive
# such as C: and file: are none. An @ in the path, as in /@team/app, passes only right after a slash and behind a host with
# a dot and no port, because text before an @ can be a sign-in part whose password or token holds a slash.
ADDRESS = re.compile(r"(?!file:)(?:[a-z][a-z+]*://(?:[^\s@]+|[^\s/@:][^\s/@:.]*\.[^\s/@:]+/(?:[^\s@]|(?<=/)@)*)|[^\s/:]{2,}:(?!//)\S+)", re.I)
# Common forms of a password, not every form: behind ://, a colon and a later @ before the first slash; or, in a word with
# no scheme, a colon and an @ before a host with a path. An image digest is none, and neither is a version in the path of the
# short form, such as example.com:app@v2/x. After user@host: in a word with no scheme stands a path, which can hold an @.
# The first colon behind :// and the first dot after the first character are the only ones tried: a later one finds no more.
ADDRESS_PASSWORD = re.compile(r"://[^/\s:]*:[^/\s]+@|(?<!\S)(?![^/\s:@][^/\s:@.]*\.[^/\s:@]+:[^/\s:@]+@v\d[\d.]*/)"
                              r"[^/\s:@]+:[^/\s]+@(?!sha\d+:)[^/\s@]+[/:]")
# The run kinds whose register a re-audit can take as its input.
REAUDIT_INPUTS = ("audit", "re-audit")


class InputError(Exception):
    """An input this tool cannot read: the caller exits 2, never a traceback."""


def read_text(path: Path, what: str) -> str:
    try:
        data = sys.stdin.buffer.read(SIZE_CAP + 1) if str(path) == "-" else path.read_bytes()
    except OSError as exc:
        raise InputError(f"{what} {path} cannot be read: {exc}") from None
    if len(data) > SIZE_CAP:
        raise InputError(f"{what} {path} is {len(data)} bytes, over the cap of {SIZE_CAP}")
    try:
        return data.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise InputError(f"{what} {path} is not UTF-8: {exc}") from None


def read_json(path: Path, what: str):
    text = read_text(path, what)
    try:
        value = json.loads(text)
    except RecursionError:
        raise InputError(f"{what} {path} nests deeper than {MAX_DEPTH} levels") from None
    except ValueError as exc:
        raise InputError(f"{what} {path} is not 1 JSON document: {exc}") from None
    problem = unreadable(value)
    if problem:
        raise InputError(f"{what} {path} {problem}")
    return value


def unreadable(value):
    """Why a decoded JSON value cannot be checked, or None: nesting deeper than MAX_DEPTH, or a
    string or object key that holds a lone UTF-16 surrogate (U+D800 to U+DFFF), which a JSON escape
    can write but UTF-8 cannot encode. Iterative, so a deep value raises no RecursionError."""
    stack = [(value, 1, "the top level")]
    while stack:
        item, depth, where = stack.pop()
        if depth > MAX_DEPTH:
            return f"nests deeper than {MAX_DEPTH} levels, at {where}"
        if isinstance(item, str):
            if LONE_SURROGATE.search(item):
                return f"holds a lone surrogate (U+D800 to U+DFFF), which UTF-8 cannot encode, in {where}"
        elif isinstance(item, list):
            stack.extend((entry, depth + 1, f"{where}[{n}]") for n, entry in enumerate(item))
        elif isinstance(item, dict):
            for key, entry in item.items():
                if LONE_SURROGATE.search(key):
                    return (f"holds a lone surrogate (U+D800 to U+DFFF), which UTF-8 cannot encode, in a key "
                            f"of {where}")
                stack.append((entry, depth + 1, f"{where}.{_key(key)}"))
    return None


def _load_shape(path: Path, what: str, version: int, enum_names: tuple, fields: dict) -> dict:
    """A schema as data, checked for the exact shape this tool is written for; InputError otherwise."""
    schema = read_json(path, what)
    if not isinstance(schema, dict):
        raise InputError(f"{what} {path}: the top level is not an object")
    expected_keys = {"schema_version", "what", "enums"} | set(fields)
    if set(schema) != expected_keys:
        raise InputError(f"{what} {path}: its keys are not exactly {sorted(expected_keys)}")
    if type(schema["schema_version"]) is not int or schema["schema_version"] != version:
        raise InputError(f"{what} {path}: schema_version is {schema['schema_version']!r}, not {version}")
    if not isinstance(schema["what"], str) or not schema["what"]:
        raise InputError(f"{what} {path}: 'what' is not a sentence")
    enums = schema["enums"]
    if not isinstance(enums, dict) or set(enums) != set(enum_names):
        raise InputError(f"{what} {path}: enums are not exactly {sorted(enum_names)}")
    for name, values in enums.items():
        if (not isinstance(values, list) or not values or len(set(values)) != len(values)
                or not all(isinstance(v, str) and v for v in values)):
            raise InputError(f"{what} {path}: enum {name} is not a list of distinct non-empty strings")
    for obj, (required, optional) in fields.items():
        tables = schema[obj]
        if not isinstance(tables, dict) or set(tables) != {"required", "optional"}:
            raise InputError(f"{what} {path}: {obj} does not hold exactly a required and an optional table")
        for part, names in (("required", required), ("optional", optional)):
            table = tables[part]
            if not isinstance(table, dict) or tuple(table) != names:
                raise InputError(f"{what} {path}: {obj}.{part} does not name exactly, in order: {list(names)}")
            if not all(isinstance(v, str) and v for v in table.values()):
                raise InputError(f"{what} {path}: {obj}.{part} holds a meaning that is not a sentence")
    return schema


def load_schema(path: Path) -> dict:
    """The report schema as data, checked for the exact shape this tool is written for; InputError otherwise."""
    return _load_shape(path, "schema", SCHEMA_VERSION, ENUM_NAMES, FIELDS)


def load_records_schema(path: Path) -> dict:
    """The records schema as data, checked for the exact shape this tool is written for; InputError otherwise.

    The run kinds, artefact kinds and media types must be exactly those the records rules in code are
    keyed on, in any order; --check-records-schema compares their order with the method."""
    schema = _load_shape(path, "records schema", RECORDS_SCHEMA_VERSION, RECORDS_ENUM_NAMES, RECORDS_FIELDS)
    for name, known in (("run_kind", tuple(RUN_ARTEFACTS)), ("artefact_kind", ARTEFACT_KINDS),
                        ("media_type", MEDIA_TYPES)):
        if set(schema["enums"][name]) != set(known):
            raise InputError(f"records schema {path}: enum {name} is not exactly {list(known)}, "
                             f"the values this tool's records rules are written for")
    return schema


def _fields(out: list, value: dict, obj: str, where: str, fields: dict = FIELDS) -> bool:
    """Record unknown and missing fields of value against fields[obj]; False when value is no object."""
    if not isinstance(value, dict):
        out.append(f"{where}: not an object")
        return False
    required, optional = fields[obj]
    for key in value:
        if key not in required and key not in optional:
            out.append(f"{where}.{_key(key)}: a field the schema does not name")
    for key in required:
        if key not in value:
            out.append(f"{where}.{key}: a required field is missing")
    return True


def _text(out: list, value, where: str) -> bool:
    if not isinstance(value, str) or not value.strip():
        out.append(f"{where}: not a non-empty string")
        return False
    return True


def _id_problem(value, mode, provisional: bool):
    """Why value is not a finding ID that a report in mode may name, or None.

    An ID of the form F-001 onwards is named in every mode. A provisional ID, N-[slug]-[n], is named
    only when the mode is change review, and only where provisional is true: in a report checked
    against this schema (schema_version 2), or in a records file at records_schema_version 2."""
    if not isinstance(value, str):
        return "not a finding ID of the form F-001 onwards"
    if FINDING_ID.fullmatch(value):
        return None
    if PROVISIONAL_ID.fullmatch(value):
        if mode != PROVISIONAL_MODE:
            return (f"{value} is a provisional ID, which only a change review gives; a report in another "
                    f"mode names it only in a finding's provisional_id")
        if not provisional:
            return (f"{value} is a provisional ID, which a records file holds only at records_schema_version "
                    f"{PROVISIONAL_SINCE}")
        return None
    if mode == PROVISIONAL_MODE and provisional:
        return f"{value!r} is not of the form F-001 onwards, or N-[slug]-[n] from N-[slug]-1 in a change review"
    return f"{value!r} is not of the form F-001 onwards"


def _finding_entry(out: list, entry: dict, where: str, enums: dict, ids: list, mode=None,
                   provisional: bool = True, provisional_ids: list = None) -> None:
    if not _fields(out, entry, "finding", where):
        return
    for key in ("id", "requirement", "component", "finding", "status"):
        if key in entry:
            _text(out, entry[key], f"{where}.{key}")
    fid = entry.get("id")
    if isinstance(fid, str):
        problem = _id_problem(fid, mode, provisional)
        if problem:
            out.append(f"{where}.id: {problem}")
        elif fid in ids:
            out.append(f"{where}.id: {fid} repeats an earlier finding's ID, and an ID is never reused")
        else:
            ids.append(fid)
    if "provisional_id" in entry:
        pid = entry["provisional_id"]
        if mode != "audit":
            out.append(f"{where}.provisional_id: carried only when the mode is audit, where a full report "
                       f"records the final ID it assigns a provisional one")
        elif not provisional:
            out.append(f"{where}.provisional_id: a records file holds a provisional ID only at "
                       f"records_schema_version {PROVISIONAL_SINCE}")
        if not isinstance(pid, str) or not PROVISIONAL_ID.fullmatch(pid):
            out.append(f"{where}.provisional_id: not a provisional ID of the form N-[slug]-[n] from N-[slug]-1")
        elif provisional_ids is not None:
            if pid in provisional_ids:
                out.append(f"{where}.provisional_id: {pid} is the provisional ID of an earlier finding; each "
                           f"provisional ID takes 1 final ID")
            else:
                provisional_ids.append(pid)
    status = entry.get("status")
    if isinstance(status, str) and status not in enums["status"]:
        out.append(f"{where}.status: {status!r} is not 1 of the status labels")
    has_evidence = "evidence" in entry
    if has_evidence:
        evidence = entry["evidence"]
        if not isinstance(evidence, list) or not evidence:
            out.append(f"{where}.evidence: not an array of at least 1 evidence object")
        else:
            for n, item in enumerate(evidence):
                ewhere = f"{where}.evidence[{n}]"
                if _fields(out, item, "evidence", ewhere):
                    if "detail" in item:
                        _text(out, item["detail"], f"{ewhere}.detail")
                    if "provenance" in item and item["provenance"] not in enums["provenance"]:
                        out.append(f"{ewhere}.provenance: {item['provenance']!r} is not 1 of the provenance labels")
    if "unsourced" in entry and entry["unsourced"] is not True:
        out.append(f"{where}.unsourced: only true marks a finding as unsourced")
    if has_evidence and entry.get("unsourced") is True:
        out.append(f"{where}: a finding carries evidence or is labelled unsourced, not both")
    if not has_evidence and "unsourced" not in entry:
        out.append(f"{where}: a finding carries evidence or is labelled unsourced; this one has neither")
    if status == "GAP":
        for key in ("severity", "severity_rationale"):
            if key not in entry:
                out.append(f"{where}.{key}: required on a GAP finding")
    else:
        for key in ("severity", "severity_rationale"):
            if key in entry:
                out.append(f"{where}.{key}: severity is assigned to GAP findings only")
    if "severity" in entry and entry["severity"] not in enums["severity"]:
        out.append(f"{where}.severity: {entry['severity']!r} is not on the severity scale")
    if "severity_rationale" in entry:
        _text(out, entry["severity_rationale"], f"{where}.severity_rationale")
    if "potential_impact_if_confirmed" in entry:
        if status not in ("REASONED", "UNTESTED"):
            out.append(f"{where}.potential_impact_if_confirmed: only a REASONED or UNTESTED finding "
                       f"carries a potential impact if confirmed, never beside a severity")
        if entry["potential_impact_if_confirmed"] not in enums["severity"]:
            out.append(f"{where}.potential_impact_if_confirmed: "
                       f"{entry['potential_impact_if_confirmed']!r} is not on the severity scale")
    if status == "UNTESTED":
        for key in UNTESTED_FIELDS:
            if key not in entry:
                out.append(f"{where}.{key}: an UNTESTED finding states the blocking condition, the "
                           f"check that would resolve it, and who can run it")
            else:
                _text(out, entry[key], f"{where}.{key}")
    else:
        for key in UNTESTED_FIELDS:
            if key in entry:
                out.append(f"{where}.{key}: carried by an UNTESTED finding only")
    if "linked_findings" in entry:
        links = entry["linked_findings"]
        if not isinstance(links, list) or not links:
            out.append(f"{where}.linked_findings: not an array of at least 1 finding ID")
        else:
            for n, link in enumerate(links):
                problem = _id_problem(link, mode, provisional)
                if problem:
                    out.append(f"{where}.linked_findings[{n}]: {problem}")
                elif link == fid:
                    out.append(f"{where}.linked_findings[{n}]: a finding is not linked to itself")
    for key in ("reference", "root_cause", "likelihood", "impact", "assumptions", "confidence",
                "owner", "remediation", "remediation_source", "reverification_check"):
        if key in entry:
            _text(out, entry[key], f"{where}.{key}")
    if "checked_at" in entry and _text(out, entry["checked_at"], f"{where}.checked_at") \
            and not _is_date(entry["checked_at"], DATE_OR_UTC):
        out.append(f"{where}.checked_at: {entry['checked_at']!r} is not a date of the form YYYY-MM-DD, "
                   f"YYYY-MM-DDTHH:MMZ or YYYY-MM-DDTHH:MM:SSZ")
    if "not_rechecked" in entry and entry["not_rechecked"] is not True:
        out.append(f"{where}.not_rechecked: only true marks a finding as not re-checked")
    if "checked_at" in entry and entry.get("not_rechecked") is True:
        out.append(f"{where}: a finding carries the date of its re-check or is marked not re-checked, not both")


def _is_date(value: str, form) -> bool:
    """True when value matches form and names a real date (and time), in UTC where a time is given."""
    if not form.fullmatch(value):
        return False
    for layout in ("%Y-%m-%d", "%Y-%m-%dT%H:%MZ", "%Y-%m-%dT%H:%M:%SZ"):
        try:
            datetime.datetime.strptime(value, layout)
            return True
        except ValueError:
            continue
    return False


def _revision(out: list, entry: dict, where: str) -> None:
    if not _fields(out, entry, "revision", where):
        return
    if "identifier" in entry:
        _text(out, entry["identifier"], f"{where}.identifier")
    kind = entry.get("kind")
    if kind is not None and (not isinstance(kind, str) or kind not in REVISION_KINDS):
        out.append(f"{where}.kind: {kind!r} is not repository, document or live")
        return
    if kind is None:
        return
    needed = REVISION_KINDS[kind]
    for key in needed:
        if key not in entry:
            out.append(f"{where}.{key}: required on a {kind} revision")
    for other in set(sum((v for v in REVISION_KINDS.values()), ())) - set(needed):
        if other in entry:
            out.append(f"{where}.{other}: not a field of a {kind} revision")
    if "uncommitted_changes" in entry and not isinstance(entry["uncommitted_changes"], bool):
        out.append(f"{where}.uncommitted_changes: not true or false")
    for key in ("commit", "version_or_date", "observed_at"):
        if key in entry:
            _text(out, entry[key], f"{where}.{key}")


def _coverage(out: list, entry: dict, where: str, enums: dict) -> None:
    if not _fields(out, entry, "coverage", where):
        return
    for key in ("workstream", "reason"):
        if key in entry:
            _text(out, entry[key], f"{where}.{key}")
    if "state" in entry and entry["state"] not in enums["coverage_state"]:
        out.append(f"{where}.state: {entry['state']!r} is not 1 of the coverage states")
    counts = entry.get("counts")
    if counts is None:
        return
    if not isinstance(counts, dict) or set(counts) != set(enums["status"]):
        out.append(f"{where}.counts: not 1 count per status label, keyed by exactly the status labels")
        return
    for label, count in counts.items():
        if type(count) is not int or count < 0:
            out.append(f"{where}.counts.{label}: not a whole number of 0 or more")


def _comparison(out: list, entry: dict, where: str, ids: list, mode=None, provisional: bool = True) -> None:
    if not _fields(out, entry, "comparison", where):
        return

    def check_id(value, vwhere: str, resolve: bool) -> None:
        problem = _id_problem(value, mode, provisional)
        if problem:
            out.append(f"{vwhere}: {problem}")
        elif resolve and value not in ids:
            out.append(f"{vwhere}: {value} is not the ID of a finding in this document")

    for key, extra, resolve in (("new", None, True), ("resolved", "check", False),
                                ("still_open", None, True), ("changed", "reason", True),
                                ("not_rechecked", "reason", False)):
        if key not in entry:
            continue
        values = entry[key]
        if not isinstance(values, list):
            out.append(f"{where}.{key}: not an array")
            continue
        for n, item in enumerate(values):
            vwhere = f"{where}.{key}[{n}]"
            if extra is None:
                check_id(item, vwhere, resolve)
                continue
            if not isinstance(item, dict) or set(item) != {"id", extra}:
                out.append(f"{vwhere}: not an object of exactly id and {extra}")
                continue
            check_id(item["id"], f"{vwhere}.id", resolve)
            _text(out, item[extra], f"{vwhere}.{extra}")


def validate(report, schema: dict, provisional: bool = True) -> list:
    """The findings for 1 report against the loaded schema; [] when it is valid.

    provisional is false for a report json in a records file at records_schema_version 1, which
    holds no provisional ID; a report checked on its own is checked against this schema
    (schema_version 2), where a change review's provisional IDs are named."""
    out: list = []
    enums = schema["enums"]
    if not _fields(out, report, "report", "report"):
        return out
    if "method_version" in report:
        if _text(out, report["method_version"], "report.method_version") \
                and not METHOD_VERSION.fullmatch(report["method_version"]):
            out.append(f"report.method_version: {report['method_version']!r} is not of the form N.N.N")
    mode = report.get("mode")
    if mode is not None and mode not in enums["mode"]:
        out.append(f"report.mode: {mode!r} is not 1 of the modes")
    state = report.get("state")
    if state is not None and state not in enums["run_state"]:
        out.append(f"report.state: {state!r} is not complete, partial or incomplete")
    if state in ("partial", "incomplete") and "state_reason" not in report:
        out.append("report.state_reason: a partial run states its scope and an incomplete run its "
                   "reason; required unless the state is complete")
    if "state_reason" in report:
        _text(out, report["state_reason"], "report.state_reason")
    if mode == "change review":
        if "scope" not in report:
            out.append('report.scope: a change review states its scope as '
                       '"partial: change review of [base] to [head]"')
        elif _text(out, report["scope"], "report.scope") and not SCOPE_LINE.fullmatch(report["scope"]):
            out.append('report.scope: not a line "partial: change review of [base] to [head]"')
    elif "scope" in report:
        _text(out, report["scope"], "report.scope")
    if mode == "audit":
        if "revisions" not in report:
            out.append("report.revisions: an audit report records the revisions assessed; "
                       "required when the mode is audit")
        if "coverage" not in report:
            out.append("report.coverage: an audit report presents coverage, 1 row per plan "
                       "workstream; required when the mode is audit")
    if "revisions" in report:
        if not isinstance(report["revisions"], list):
            out.append("report.revisions: not an array")
        else:
            for n, entry in enumerate(report["revisions"]):
                _revision(out, entry, f"report.revisions[{n}]")
    if "coverage" in report:
        if not isinstance(report["coverage"], list):
            out.append("report.coverage: not an array")
        else:
            for n, entry in enumerate(report["coverage"]):
                _coverage(out, entry, f"report.coverage[{n}]", enums)
    ids: list = []
    provisional_ids: list = []
    if "findings" in report:
        if not isinstance(report["findings"], list):
            out.append("report.findings: not an array")
        else:
            for n, entry in enumerate(report["findings"]):
                _finding_entry(out, entry, f"report.findings[{n}]", enums, ids, mode, provisional,
                               provisional_ids)
    for n, entry in enumerate(report.get("findings") or [] if isinstance(report.get("findings"), list) else []):
        if isinstance(entry, dict) and isinstance(entry.get("linked_findings"), list):
            for m, link in enumerate(entry["linked_findings"]):
                if _id_problem(link, mode, provisional) is None and link != entry.get("id") \
                        and link not in ids:
                    out.append(f"report.findings[{n}].linked_findings[{m}]: {link} is not the ID of a "
                               f"finding in this document")
    if "comparison" in report:
        _comparison(out, report["comparison"], "report.comparison", ids, mode, provisional)
    return out


def check_method(schema: dict, method_text: str, audit_text: str) -> list:
    """The findings of the method-sync check; [] when every extracted list matches the schema.

    Raises InputError when a pinned pattern finds nothing, so a reworded method fails closed."""
    out = []
    section = STATUS_SECTION.search(method_text)
    if not section:
        raise InputError('the method holds no section between "## 4. Status labels" and the next "## " heading')
    labels = STATUS_LABEL.findall(section.group(1))
    if not labels:
        raise InputError('no "- LABEL: " line was extracted from the method\'s section 4')
    severity = SEVERITY_SCALE.search(method_text)
    if not severity:
        raise InputError("the severity scale was not extracted from the method's section 6")
    provenance = PROVENANCE_LABELS.search(method_text)
    if not provenance:
        raise InputError("the 2 provenance labels were not extracted from the method's section 5")
    run_states = RUN_STATES.search(audit_text)
    if not run_states:
        raise InputError("the run states were not extracted from the audit prompt's Phase 4 item 1")
    coverage = COVERAGE_STATES.search(audit_text)
    if not coverage:
        raise InputError("the coverage states were not extracted from the audit prompt's Phase 4 item 4")
    enums = schema["enums"]
    for name, extracted in (("status", labels),
                            ("severity", severity.group(1).split(", ")),
                            ("provenance", [provenance.group(1).lower(), provenance.group(2).lower()]),
                            ("run_state", list(run_states.groups())),
                            ("coverage_state", coverage.group(1).split(", "))):
        if enums[name] != extracted:
            out.append(f"enums.{name}: the schema holds {enums[name]} and the extracted list is {extracted}")
    return out


def canonical_json(value) -> bytes:
    """The canonical serialization the records schema names: keys sorted, ',' and ':', UTF-8."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def artefact_sha256(media_type: str, content) -> str:
    """The SHA-256 of an artefact's content, as the records schema defines it for its media type."""
    if media_type == "application/json":
        return hashlib.sha256(canonical_json(content)).hexdigest()
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def _strings(value, where: str):
    """Every string in a JSON value, object keys included, each with the place it sits."""
    if isinstance(value, str):
        yield where, value
    elif isinstance(value, list):
        for n, item in enumerate(value):
            yield from _strings(item, f"{where}[{n}]")
    elif isinstance(value, dict):
        for key, item in value.items():
            yield f"{where} (a key)", key
            yield from _strings(item, f"{where}.{key}")


def secret_findings(value, where: str) -> list:
    """The secret-pattern refusals for a JSON value: the place and the pattern, never the matched text."""
    out = []
    for place, text in _strings(value, where):
        for name, pattern in SECRET_PATTERNS:
            if pattern.search(text):
                out.append(f"{place}: holds text of the form of {_a(name)}; a records file never holds a "
                           f"secret value (the matched text is not printed)")
    return out


def _a(phrase: str) -> str:
    """The phrase with its indefinite article: an audit, an AWS access key ID, a re-audit, a plan."""
    return f"{'an' if phrase[:1] in 'aeiouAEIOU' else 'a'} {phrase}"


def _run_number(run_id: str) -> int:
    return int(run_id[2:])


def _finding_number(fid: str) -> int:
    """The number of a final finding ID, F-001 onwards, for the rule that a new finding takes the next
    unused number. A provisional ID, N-[slug]-[n], has no place in that order until a full report
    assigns it a final ID, so it is never passed here: _artefacts gives the records rules the final
    IDs of a report json only. A caller that passes any other value is a defect, which this raises
    on rather than read a wrong number."""
    if not isinstance(fid, str) or not FINDING_ID.fullmatch(fid):
        raise ValueError(f"_finding_number reads a finding ID of the form F-001 onwards, not {fid!r}")
    return int(fid[2:])


def _mapping(out: list, value, where: str):
    """Check a run's provisional_ids; return its well-formed entries as {provisional: final}, or None."""
    if not isinstance(value, list) or not value:
        out.append(f"{where}: not an array of at least 1 object of exactly provisional and final")
        return None
    mapping: dict = {}
    finals: set = set()
    for n, item in enumerate(value):
        iwhere = f"{where}[{n}]"
        if not isinstance(item, dict) or set(item) != {"provisional", "final"}:
            out.append(f"{iwhere}: not an object of exactly provisional and final")
            continue
        prov, final = item["provisional"], item["final"]
        good = True
        if not isinstance(prov, str) or not PROVISIONAL_ID.fullmatch(prov):
            out.append(f"{iwhere}.provisional: not a provisional ID of the form N-[slug]-[n] from N-[slug]-1")
            good = False
        elif prov in mapping:
            out.append(f"{iwhere}.provisional: {prov} is mapped more than once")
            good = False
        if not isinstance(final, str) or not FINDING_ID.fullmatch(final):
            out.append(f"{iwhere}.final: not a finding ID of the form F-001 onwards")
            good = False
        elif final in finals:
            out.append(f"{iwhere}.final: {final} is the final ID of more than 1 provisional ID")
            good = False
        if good:
            mapping[prov] = final
            finals.add(final)
    return mapping


def _artefacts(out: list, run: dict, where: str, kind, renums: dict, schema: dict, provisional: bool = True):
    """Check a run's artefacts; return (the final finding IDs of its report json, its findings'
    provisional_id mapping as {final: provisional}), each None where the run has no report json."""
    artefacts = run.get("artefacts")
    if artefacts is None:
        return None, None
    if not isinstance(artefacts, list) or not artefacts:
        out.append(f"{where}.artefacts: not an array of at least 1 artefact object")
        return None, None
    counts: dict = {}
    report_ids = None
    report_map = None
    for n, artefact in enumerate(artefacts):
        awhere = f"{where}.artefacts[{n}]"
        if not _fields(out, artefact, "artefact", awhere, RECORDS_FIELDS):
            continue
        akind = artefact.get("kind")
        if akind is not None and akind not in renums["artefact_kind"]:
            out.append(f"{awhere}.kind: {akind!r} is not 1 of the artefact kinds")
            akind = None
        if akind is not None:
            counts[akind] = counts.get(akind, 0) + 1
        media = artefact.get("media_type")
        if media is not None and media not in renums["media_type"]:
            out.append(f"{awhere}.media_type: {media!r} is not 1 of the media types")
            media = None
        if akind is not None and media is not None:
            expected = "application/json" if akind == JSON_ARTEFACT else "text/markdown"
            if media != expected:
                out.append(f"{awhere}.media_type: a {akind} artefact is {expected}, not {media}")
                media = None
        content_ok = False
        if "content" in artefact and media is not None:
            content = artefact["content"]
            if media == "text/markdown":
                content_ok = _text(out, content, f"{awhere}.content")
            elif not isinstance(content, dict):
                out.append(f"{awhere}.content: a report json holds the report object itself")
            else:
                content_ok = True
                for line in validate(content, schema, provisional):
                    out.append(f"{awhere}.content: {line}")
                if kind in REPORT_MODE_OF_RUN and content.get("mode") != REPORT_MODE_OF_RUN[kind]:
                    out.append(f"{awhere}.content.mode: a report json on {_a(kind)} run has the mode "
                               f"{REPORT_MODE_OF_RUN[kind]!r}, not {content.get('mode')!r}")
                for key in ("method_version", "state"):
                    if key in run and content.get(key) != run[key]:
                        out.append(f"{awhere}.content.{key}: {content.get(key)!r} is not the run's "
                                   f"{key}, {run[key]!r}")
                findings = content.get("findings")
                if report_ids is None and isinstance(findings, list):
                    # Final IDs only, of the form F-001 onwards. A change review's provisional IDs
                    # (N-[slug]-[n]) are left out on purpose: the named-finding check and the rule
                    # that a new finding takes the next unused number read these IDs, and
                    # _finding_number reads no provisional ID. A provisional ID enters that order
                    # through the final ID a later full report assigns it.
                    report_ids = [f["id"] for f in findings if isinstance(f, dict)
                                  and isinstance(f.get("id"), str) and FINDING_ID.fullmatch(f["id"])]
                    report_map = {f["id"]: f["provisional_id"] for f in findings if isinstance(f, dict)
                                  and isinstance(f.get("id"), str) and FINDING_ID.fullmatch(f["id"])
                                  and isinstance(f.get("provisional_id"), str)}
        if "sha256" in artefact:
            digest = artefact["sha256"]
            if not isinstance(digest, str) or not SHA256_HEX.fullmatch(digest):
                out.append(f"{awhere}.sha256: not 64 lowercase hexadecimal digits")
            elif content_ok and digest != artefact_sha256(media, artefact["content"]):
                out.append(f"{awhere}.sha256: does not match the SHA-256 of the content, computed again; "
                           f"the artefact is corrupted, truncated or changed")
    if kind in RUN_ARTEFACTS:
        exactly, at_most = RUN_ARTEFACTS[kind]
        for akind in exactly:
            if counts.get(akind, 0) != 1:
                out.append(f"{where}.artefacts: {_a(kind)} run holds exactly 1 {akind} artefact, "
                           f"and this one holds {counts.get(akind, 0)}")
        for akind in at_most:
            if counts.get(akind, 0) > 1:
                out.append(f"{where}.artefacts: {_a(kind)} run holds at most 1 {akind} artefact, "
                           f"and this one holds {counts[akind]}")
        for akind in counts:
            if akind not in exactly and akind not in at_most:
                out.append(f"{where}.artefacts: {_a(kind)} run holds no {akind} artefact")
    return report_ids, report_map


def _earlier(out: list, value, vwhere: str, seen: dict, kinds: tuple) -> None:
    """Check that value is the run_id of an earlier run in this file whose kind is 1 of kinds."""
    if not isinstance(value, str) or not RUN_ID.fullmatch(value):
        out.append(f"{vwhere}: not a run ID of the form R-001 onwards")
    elif value not in seen:
        out.append(f"{vwhere}: {value} is not the ID of an earlier run in this file")
    elif seen[value]["kind"] not in kinds:
        out.append(f"{vwhere}: {value} is {_a(seen[value]['kind'])} run, not 1 of: {', '.join(kinds)}")


def validate_records(records, rschema: dict, schema: dict) -> list:
    """The findings for 1 records file against the loaded records schema and report schema; [] when valid."""
    out: list = []
    renums = rschema["enums"]
    if not _fields(out, records, "records", "records", RECORDS_FIELDS):
        return out
    version = records.get("records_schema_version")
    if "records_schema_version" in records and (type(version) is not int or version not in RECORDS_FILE_VERSIONS):
        out.append(f"records.records_schema_version: {version!r} is not 1 or 2")
    # Provisional IDs (the project owner's decision of 2026-11-17) only in a file at version 2: a
    # file at 1 was written before them.
    provisional = type(version) is int and version in RECORDS_FILE_VERSIONS and version >= PROVISIONAL_SINCE
    if "target" in records and _fields(out, records["target"], "target", "records.target", RECORDS_FIELDS):
        for key in ("name", "kind", "identifier"):
            if key in records["target"]:
                _text(out, records["target"][key], f"records.target.{key}")
    if "relationship" in records and records["relationship"] not in renums["relationship"]:
        out.append(f"records.relationship: {records['relationship']!r} is not 1 of the relationships")
    runs = records.get("runs")
    if runs is not None and (not isinstance(runs, list) or not runs):
        out.append("records.runs: not an array of at least 1 run object")
        runs = None
    seen: dict = {}
    last_number = 0
    # Each provisional ID mapped so far, and each final ID it was mapped to: {ID: (other ID, where)}.
    mapped: dict = {}
    mapped_finals: dict = {}
    for n, run in enumerate(runs or []):
        where = f"records.runs[{n}]"
        if not _fields(out, run, "run", where, RECORDS_FIELDS):
            continue
        run_id = run.get("run_id")
        if "run_id" in run and _text(out, run_id, f"{where}.run_id"):
            if not RUN_ID.fullmatch(run_id):
                out.append(f"{where}.run_id: {run_id!r} is not of the form R-001 onwards")
                run_id = None
            elif run_id in seen:
                out.append(f"{where}.run_id: {run_id} repeats an earlier run's ID, and an ID is never reused")
                run_id = None
            elif _run_number(run_id) <= last_number:
                out.append(f"{where}.run_id: {run_id} is not higher than the ID of the run before it; "
                           f"runs are numbered in the order written")
            if run_id is not None:
                last_number = max(last_number, _run_number(run_id))
        else:
            run_id = None
        kind = run.get("kind")
        if kind is not None and kind not in renums["run_kind"]:
            out.append(f"{where}.kind: {kind!r} is not 1 of the run kinds")
            kind = None
        if "method_version" in run and _text(out, run["method_version"], f"{where}.method_version") \
                and not METHOD_VERSION.fullmatch(run["method_version"]):
            out.append(f"{where}.method_version: {run['method_version']!r} is not of the form N.N.N")
        if "written_at" in run and _text(out, run["written_at"], f"{where}.written_at") \
                and not _is_date(run["written_at"], UTC_DATETIME):
            out.append(f"{where}.written_at: {run['written_at']!r} is not a UTC date and time of the form "
                       f"YYYY-MM-DDTHH:MMZ or YYYY-MM-DDTHH:MM:SSZ")
        if kind == "plan":
            for key in ("state", "state_reason", "revisions"):
                if key in run:
                    out.append(f"{where}.{key}: a plan run carries no {key}")
        elif kind is not None:
            state = run.get("state")
            if "state" not in run:
                out.append(f"{where}.state: required on every run kind except plan")
            elif state not in schema["enums"]["run_state"]:
                out.append(f"{where}.state: {state!r} is not complete, partial or incomplete")
            if state in ("partial", "incomplete") and "state_reason" not in run:
                out.append(f"{where}.state_reason: a partial run states its scope and an incomplete run "
                           f"its reason; required unless the state is complete")
            if "state_reason" in run:
                _text(out, run["state_reason"], f"{where}.state_reason")
            if kind in REVISION_RUNS and "revisions" not in run:
                out.append(f"{where}.revisions: required on an audit, re-audit or change review run")
            if "revisions" in run:
                if not isinstance(run["revisions"], list):
                    out.append(f"{where}.revisions: not an array")
                else:
                    for m, entry in enumerate(run["revisions"]):
                        _revision(out, entry, f"{where}.revisions[{m}]")
        if kind == "audit":
            has_plan, has_reason = "executes_plan" in run, "plan_absent_reason" in run
            if has_plan == has_reason:
                out.append(f"{where}: an audit run carries executes_plan or plan_absent_reason, exactly 1 of the 2")
            if has_plan:
                _earlier(out, run["executes_plan"], f"{where}.executes_plan", seen, ("plan",))
            if has_reason:
                _text(out, run["plan_absent_reason"], f"{where}.plan_absent_reason")
        elif kind is not None:
            for key in ("executes_plan", "plan_absent_reason"):
                if key in run:
                    out.append(f"{where}.{key}: carried by an audit run only")
        if kind == "re-audit":
            for key in ("reaudit_of", "named_findings", "owner_confirmed_at"):
                if key not in run:
                    out.append(f"{where}.{key}: required on a re-audit run")
            if "reaudit_of" in run:
                _earlier(out, run["reaudit_of"], f"{where}.reaudit_of", seen, ("audit", "re-audit"))
            if "named_findings" in run:
                named = run["named_findings"]
                if not isinstance(named, list) or not named:
                    out.append(f"{where}.named_findings: not an array of at least 1 finding ID")
                else:
                    for m, fid in enumerate(named):
                        if not isinstance(fid, str) or not FINDING_ID.fullmatch(fid):
                            out.append(f"{where}.named_findings[{m}]: not a finding ID of the form F-001 onwards")
                        elif named.index(fid) != m:
                            out.append(f"{where}.named_findings[{m}]: {fid} is named more than once")
            if "owner_confirmed_at" in run:
                _text(out, run["owner_confirmed_at"], f"{where}.owner_confirmed_at")
        elif kind is not None:
            for key in ("reaudit_of", "named_findings", "owner_confirmed_at"):
                if key in run:
                    out.append(f"{where}.{key}: carried by a re-audit run only")
        mapping = None
        if "provisional_ids" in run:
            if kind is not None and kind not in MAPPING_RUNS:
                out.append(f"{where}.provisional_ids: carried by an audit or re-audit run only")
            elif not provisional:
                out.append(f"{where}.provisional_ids: carried only when records_schema_version is "
                           f"{PROVISIONAL_SINCE}")
            mapping = _mapping(out, run["provisional_ids"], f"{where}.provisional_ids")
        report_ids, report_map = _artefacts(out, run, where, kind, renums, schema, provisional)
        if mapping is not None:
            for prov, final in mapping.items():
                if prov in mapped and mapped[prov][0] != final:
                    out.append(f"{where}.provisional_ids: {prov} was mapped to {mapped[prov][0]} in "
                               f"{mapped[prov][1]}, and a provisional ID keeps the final ID it was given")
                elif final in mapped_finals and mapped_finals[final][0] != prov:
                    out.append(f"{where}.provisional_ids: {final} was the final ID of {mapped_finals[final][0]} "
                               f"in {mapped_finals[final][1]}, and an ID is never reused")
                mapped.setdefault(prov, (final, where))
                mapped_finals.setdefault(final, (prov, where))
            if report_ids is not None:
                for prov, final in mapping.items():
                    if final not in report_ids:
                        out.append(f"{where}.provisional_ids: {final}, the final ID of {prov}, is not a finding "
                                   f"in this run's report json")
                    elif report_map.get(final) != prov:
                        out.append(f"{where}.provisional_ids: finding {final} of this run's report json carries "
                                   f"the provisional_id {report_map.get(final)!r}, not {prov}")
        if report_map and provisional and kind in MAPPING_RUNS:
            if "provisional_ids" not in run:
                out.append(f"{where}.provisional_ids: required where the run's report json carries a "
                           f"provisional_id; a full report records each provisional-to-final mapping")
            elif mapping is not None:
                for final, prov in report_map.items():
                    if mapping.get(prov) != final:
                        out.append(f"{where}.provisional_ids: does not map {prov} to {final}, as finding "
                                   f"{final} of this run's report json records it")
        if run_id is not None and kind is not None:
            seen[run_id] = {"kind": kind, "where": where, "report_ids": report_ids, "run": run, "n": n}
    # Where report jsons are present: each named finding resolves in the register of the run it
    # re-audits, and a finding ID new in a later report json is higher than every earlier one.
    for info in seen.values():
        run = info["run"]
        ref = run.get("reaudit_of")
        source = seen.get(ref) if info["kind"] == "re-audit" and isinstance(ref, str) else None
        if (source is None or source["n"] >= info["n"] or source["report_ids"] is None
                or not isinstance(run.get("named_findings"), list)):
            continue
        for m, fid in enumerate(run["named_findings"]):
            if isinstance(fid, str) and FINDING_ID.fullmatch(fid) and fid not in source["report_ids"]:
                out.append(f"{info['where']}.named_findings[{m}]: {fid} is not a finding in the report json "
                           f"of {run['reaudit_of']}")
    earlier: set = set()
    highest = 0
    for info in seen.values():
        if info["report_ids"] is None:
            continue
        new = [fid for fid in info["report_ids"] if fid not in earlier]
        for fid in new:
            if earlier and _finding_number(fid) <= highest:
                out.append(f"{info['where']}: finding {fid} is new in this run's report json and not higher "
                           f"than F-{highest:03d}, the highest ID of an earlier one; a new finding takes the "
                           f"next unused number")
        earlier.update(info["report_ids"])
        if info["report_ids"]:
            highest = max(highest, max(_finding_number(fid) for fid in info["report_ids"]))
    out.extend(secret_findings(records, "records"))
    return out


def compare_previous(records, previous) -> list:
    """The findings where records changes the earlier records file previous: its target, its
    relationship or any of its runs, each compared as a JSON value."""
    out = []
    if not isinstance(previous, dict) or not isinstance(previous.get("runs"), list):
        return ["previous: not a records file with a runs array"]
    if not isinstance(records, dict) or not isinstance(records.get("runs"), list):
        return ["records: not a records file with a runs array, so it cannot be compared with the previous one"]
    for key in ("target", "relationship"):
        same = _same_target if key == "target" else lambda new, old: canonical_json(new) == canonical_json(old)
        if not same(records.get(key), previous.get(key)):
            out.append(f"records.{key}: differs from the previous records file; it is fixed for the life of the file")
    runs, earlier = records["runs"], previous["runs"]
    if len(runs) < len(earlier):
        out.append(f"records.runs: holds {len(runs)} runs, fewer than the {len(earlier)} of the previous "
                   f"records file; a later run only adds a run")
    first = True
    for n, run in enumerate(earlier[:len(runs)]):
        if canonical_json(runs[n]) != canonical_json(run):
            if first and _parallel_change_reviews(runs[n], run):
                out.append(f"records.runs[{n}]: {run['run_id']} is a different change review run in each file: "
                           f"2 change reviews were given the same records file, and change reviews that run in "
                           f"parallel do not share a records file (method section 10); run them in sequence on "
                           f"1 file")
            else:
                out.append(f"records.runs[{n}]: differs from the same run in the previous records file; "
                           f"an earlier run is never changed")
            first = False
    return out


def _put_for_sign_in(put: str, text: str) -> str:
    """text with put in the place of each sign-in part of an address, its @ included: behind ://, all up to the last @
    before a slash or a space; elsewhere, from the first name with a colon after it up to the last @ that has a
    character other than @, a slash or a space right behind it."""
    def part(found) -> str:
        word = found[0]
        if text.endswith("://", 0, found.start()):
            return put + word[word.rindex("@") + 1:]
        name, end = NAME_AND_COLON.search(word), word.rstrip("@").rfind("@")
        return word[:name.start()] + put + word[end + 1:] if name and end >= name.end() else word
    return ADDRESS_PART.sub(part, text)


def _same_target(new, old) -> bool:
    """Whether new is the target old, or old with 1 of the 2 differences that the method's section 10 asks for ("The
    address in the target"): the sign-in part of an address left out, or an address put before the earlier identifier,
    which then stands in brackets. The earlier words are not read for an address."""
    if canonical_json(new) == canonical_json(old):
        return True
    if not isinstance(new, dict) or not isinstance(old, dict):
        return False
    bare = {key: _put_for_sign_in("", value) if isinstance(value, str) else value for key, value in old.items()}
    short = {key: SHORT_USER.sub("", value) if isinstance(value, str) else value for key, value in bare.items()}
    # The user name alone left out: bare can take a host and an @ of the path for a sign-in part. A password stays in it.
    user = {key: SHORT_USER.sub("", value) if isinstance(value, str) else value for key, value in old.items()}
    for form in (old, bare, short, user):
        if canonical_json(new) == canonical_json(form):
            return True
        earlier, now = form.get("identifier"), new.get("identifier")
        if isinstance(earlier, str) and isinstance(now, str) and now.endswith(f" ({earlier})"):
            if (ADDRESS.fullmatch(now.removesuffix(f" ({earlier})"))
                    and canonical_json({**new, "identifier": earlier}) == canonical_json(form)):
                return True
    return False


def password_warnings(records) -> list:
    """The strings of a records file's target that hold an address with a password, each by its place."""
    target = records.get("target") if isinstance(records, dict) else None
    return [f"{place}: an address here holds a password, or an @ that looks like one. A password: write the address without its "
            f"sign-in part, and change the password. None: keep the address, and check the file with --records alone (method section 10)" for place, text in _strings(target, "records.target") if ADDRESS_PASSWORD.search(text)]


def _without_secrets(text: str) -> str:
    """text without what the patterns of --records find, and without a sign-in part that _put_for_sign_in() finds. Every
    line that main() prints on a file goes through it; the 2 sets of patterns do not know every secret."""
    for _, pattern in SECRET_PATTERNS:
        text = pattern.sub("[not shown]", text)
    return _put_for_sign_in("[...]@", text)


def _key(key: str) -> str:
    """An object key for a place in a finding: as it is, or as _shown() gives it where it does not print."""
    return key if key.isprintable() else _shown(key)


def _shown(value: str, most: int = 80) -> str:
    """A text from a file or a file name, quoted, on 1 line, with what does not print escaped, and cut, by
    _without_secrets()."""
    value = _without_secrets(value)
    return repr(value if len(value) <= most else value[:most - 3] + "...")


def _highest_finding(records: dict) -> int:
    """The highest number of a finding ID of the form F-001 anywhere in the runs of a records file, 0 for none."""
    return max((int(number) for _, text in _strings(records["runs"], "runs") for number in FINDING_IN_TEXT.findall(text)),
               default=0)


def _target_line(letter: str, target: dict, numbers: list, highest: int) -> str:
    """The line of the list on 1 target: what the files hold of it, which files, and the highest finding ID."""
    if secret_findings(target, "target"):
        held = "holds text that --records refuses, so it is not shown and cannot be compared"
    else:
        held = f"name {_shown(target['name'], 300)}, identifier {_shown(target['identifier'], 300)}"
    ids = (f"highest finding ID F-{highest:03d}, so a new finding takes F-{highest + 1:03d} or higher" if highest
           else "no finding ID, so a new finding takes F-001 or higher")
    return f"  info  target {letter}, file {', '.join(map(str, numbers))}: {held}; {ids}"


def _folder_entry(path: Path, rschema: dict, schema: dict) -> tuple:
    """(what the list says of the records file at path, whether a re-audit can use it, why it cannot be
    used, its target, its highest finding number); the 3rd is None for a file that can be read, and the
    1st and the 4th are None for one that cannot."""
    try:
        mode = os.lstat(path).st_mode
    except OSError as exc:
        return None, False, f"cannot be read: {exc.strerror}", None, 0
    if stat.S_ISLNK(mode):
        return None, False, "is a link, and a link is not followed", None, 0
    if not stat.S_ISREG(mode):
        return None, False, "is not a regular file", None, 0
    try:
        records = read_json(path, "records file")
    except InputError as exc:
        return None, False, str(exc), None, 0
    version = records.get("records_schema_version") if isinstance(records, dict) else None
    if type(version) is int and version > max(RECORDS_FILE_VERSIONS):
        return None, False, (f"is at records_schema_version {version}, newer than this tool reads "
                             f"({' or '.join(str(v) for v in RECORDS_FILE_VERSIONS)}); update the skill"), None, 0
    refused = secret_findings(records, "records")
    found = [line for line in validate_records(records, rschema, schema) if line not in refused]
    if found:
        more = f", and {len(found) - 1} more" if len(found) > 1 else ""
        return None, False, f"fails --records: {_shown(found[0])}{more}", None, 0
    runs = records["runs"]
    inputs = [run for run in runs if run["kind"] in REAUDIT_INPUTS]
    if inputs:
        last = inputs[-1]
        said = f"{last['kind']} {last['run_id']}, {last['state']}, written {last['written_at']}"
        first = next((entry for entry in last["revisions"] if "commit" in entry), None)
        if first and not refused:
            said += f", commit {_shown(first['commit'][:12])}"
            if first.get("uncommitted_changes") is True:
                said += " with uncommitted changes"
    else:
        said = "holds no audit and no re-audit"
    said += f"; runs: {', '.join(run['kind'] for run in runs)}; relationship: {records['relationship']}"
    if refused:
        said += "; holds text that --records refuses, so a run that takes it gives a new file with that text redacted"
    else:
        said += f"; target: {_shown(records['target']['name'])}"
    return said, bool(inputs), None, records["target"], _highest_finding(records)


def free_records_name(folder: Path, now=None, token=None) -> str:
    """A name for a new records file, from the UTC clock, that nothing in folder has."""
    stamp = (now or (lambda: datetime.datetime.now(datetime.timezone.utc)))().strftime(RECORDS_NAME_TIME)
    for _ in range(NAME_TRIES):
        name = f"records-{stamp}-{(token or (lambda: secrets.token_hex(2)))()}.json"
        if not os.path.lexists(folder / name):
            return name
    raise InputError(f"no free name for a new records file was found in {folder} in {NAME_TRIES} tries")


def list_records_folder(folder: Path, rschema: dict, schema: dict) -> int:
    """Print the list of --records-folder and return its exit code; InputError where folder is no
    folder to list. Nothing is created, and no file without a records name is opened."""
    if folder.name != RECORDS_FOLDER:
        raise InputError(f"{folder} is not a folder named {RECORDS_FOLDER}")
    missing = False
    try:
        mode = os.lstat(folder).st_mode
        if stat.S_ISLNK(mode):
            raise InputError(f"the records folder {folder} is a link, and a link is not followed")
        if not stat.S_ISDIR(mode):
            raise InputError(f"the records folder {folder} is not a folder")
        names = os.listdir(folder)
    except FileNotFoundError:
        if not folder.parent.is_dir():
            raise InputError(f"the records folder {folder} stands in no folder") from None
        names, missing = [], True
    except OSError as exc:
        raise InputError(f"the records folder {folder} cannot be read: {exc.strerror}") from None
    listed, usable, unusable, targets = [], [], [], {}
    for name in sorted((name for name in names if RECORDS_NAME.fullmatch(name)), reverse=True):
        said, can, why, target, highest = _folder_entry(folder / name, rschema, schema)
        if why is not None:
            unusable.append((name, why))
            continue
        listed.append(name)
        if can:
            usable.append(name)
        print(f"  file  {len(listed)}. {name}: {said}")
        same = targets.setdefault(canonical_json([target["name"], target["identifier"]]), (target, [], []))
        same[1].append(len(listed))
        same[2].append(highest)
    others = sorted(name for name in names if not RECORDS_NAME.fullmatch(name) and name != ".gitignore")
    if others:
        more = f", and {len(others) - 20} more" if len(others) > 20 else ""
        print(f"  info  other names, not opened: {', '.join(_shown(name) for name in others[:20])}{more}")
    print(f"  info  {len(usable)} of the {len(listed)} listed {'holds' if len(usable) == 1 else 'hold'} an audit or a re-audit"
          f"{', so compare the target before you use one' if usable else ''}: {', '.join(usable) or 'none'}")
    for number, (target, numbers, highest) in enumerate(targets.values(), 1):
        print(_target_line(str(number), target, numbers, max(highest)))
    if targets:
        print("  info  compare each target with the project at hand: a re-audit uses a file with another target only once the "
              "user has said that it is the same project; where 2 targets are the same project, the highest ID of both counts")
    print(f"  info  a free name for a new records file: {free_records_name(folder)}")
    for name, why in unusable:
        print(f"  FAIL  {name}: {_without_secrets(why)}")
    if unusable:
        print("  FAIL  choose no file from this list until the user has named the one to use")
        return 1
    print(f"  ok    {_without_secrets(str(folder))} {'does not exist, and was not created' if missing else 'was read, and nothing in it was changed'}")
    return 0


def _parallel_change_reviews(run, earlier_run) -> bool:
    """Whether 2 runs at the same place, the first that differs, are both change review runs under the
    same run ID: the mark of 2 change reviews given the same records file (the project owner's
    decision of 2026-11-18 on change reviews that run in parallel)."""
    return (isinstance(run, dict) and isinstance(earlier_run, dict)
            and run.get("kind") == "change review" and earlier_run.get("kind") == "change review"
            and isinstance(run.get("run_id"), str) and run.get("run_id") == earlier_run.get("run_id"))


def check_records_schema(rschema: dict, schema: dict, method_text: str) -> list:
    """The findings of the records schema check; [] when it holds.

    Raises InputError when a pinned pattern finds nothing, so a reworded method fails closed."""
    out = []
    named = set()
    for place, text in _strings(rschema, "records-schema"):
        for ref in REPORT_REFERENCE.findall(text):
            named.add(ref)
            part, _, name = ref.partition(".")
            if name:
                resolves = part == "enums" and name in schema["enums"]
            else:
                resolves = part in FIELDS and part in schema
            if not resolves:
                out.append(f"{place}: report-schema.json#{ref} names no enum or object of the report schema")
    for ref in RECORDS_REFERENCES:
        if ref not in named:
            out.append(f"records-schema: names no report-schema.json#{ref}, which the records rules in code "
                       f"rest on")
    for name, values in rschema["enums"].items():
        if name in schema["enums"]:
            out.append(f"enums.{name}: the records schema defines an enum the report schema holds")
        for rname, rvalues in schema["enums"].items():
            if list(values) == list(rvalues):
                out.append(f"enums.{name}: copies report-schema.json#enums.{rname}; refer to it instead")
    section = SECTION_10.search(method_text)
    if not section:
        raise InputError('the method holds no section headed "## 10. The report and its recipients"')
    run_kinds = RECORDS_RUN_KINDS.search(section.group(1))
    if not run_kinds:
        raise InputError('the run kinds were not extracted from the method\'s section 10: no sentence '
                         '"Each run in a records file is 1 of these kinds: ..."')
    artefact_kinds = RECORDS_ARTEFACT_KINDS.search(section.group(1))
    if not artefact_kinds:
        raise InputError('the artefact kinds were not extracted from the method\'s section 10: no sentence '
                         '"Each artefact a run holds is 1 of these kinds: ..."')
    for name, extracted in (("run_kind", run_kinds.group(1).split(", ")),
                            ("artefact_kind", artefact_kinds.group(1).split(", "))):
        if rschema["enums"][name] != extracted:
            out.append(f"enums.{name}: the records schema holds {rschema['enums'][name]} and the extracted "
                       f"list is {extracted}")
    return out


class _Parser(argparse.ArgumentParser):
    """A parser whose error text, which repeats an argument, goes through _without_secrets()."""

    def error(self, message):
        super().error(_without_secrets(message))


def main(argv) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")  # a name in another script must not end the list
    parser = _Parser(prog="validate_report.py", add_help=True)
    parser.add_argument("report", nargs="?", help="the JSON document to check")
    parser.add_argument("--schema", default=None, help="the schema (default: report-schema.json beside this file)")
    parser.add_argument("--check-method", action="store_true", help="compare the schema's enums with the method")
    parser.add_argument("--method", default="METHOD.md", help="the method text --check-method reads")
    parser.add_argument("--audit-prompt", default="prompts/audit.md", help="the audit prompt --check-method reads")
    parser.add_argument("--records", default=None, metavar="FILE", help="the records file to check")
    parser.add_argument("--records-schema", default=None,
                        help="the records schema (default: records-schema.json beside this file)")
    parser.add_argument("--previous", default=None, metavar="FILE",
                        help="with --records: the earlier records file whose runs must be kept unchanged")
    parser.add_argument("--records-folder", default=None, metavar="DIR",
                        help="the folder .auditthis at a project's root, whose records files to list")
    parser.add_argument("--check-records-schema", action="store_true",
                        help="check the records schema against the report schema and the method")
    args = parser.parse_args(argv[1:])
    modes = [name for name, given in (("REPORT", args.report is not None), ("--check-method", args.check_method),
                                      ("--records", args.records is not None),
                                      ("--records-folder", args.records_folder is not None),
                                      ("--check-records-schema", args.check_records_schema)) if given]
    if len(modes) > 1:
        print(f"  FAIL  {' and '.join(modes)} name more than 1 mode; give 1")
        return 2
    if args.previous is not None and args.records is None:
        print("  FAIL  --previous needs --records FILE")
        return 2
    def shown(path) -> str:
        return _without_secrets(str(path))

    here = Path(__file__).resolve().parent
    schema_path = Path(args.schema) if args.schema else here / "report-schema.json"
    records_schema_path = Path(args.records_schema) if args.records_schema else here / "records-schema.json"
    try:
        schema = load_schema(schema_path)
        if args.check_records_schema:
            rschema = load_records_schema(records_schema_path)
            found = check_records_schema(rschema, schema, read_text(Path(args.method), "method"))
            for line in found:
                print(f"  FAIL  {_without_secrets(line)}")
            if found:
                return 1
            print(f"  ok    every reference {shown(records_schema_path)} makes to {shown(schema_path)} resolves, it copies none "
                  f"of its enums, and its run kinds and artefact kinds match the lists extracted from {shown(args.method)}")
            return 0
        if args.records_folder is not None:
            return list_records_folder(Path(args.records_folder), load_records_schema(records_schema_path), schema)
        if args.records is not None:
            rschema = load_records_schema(records_schema_path)
            records = read_json(Path(args.records), "records file")
            previous = read_json(Path(args.previous), "previous records file") if args.previous else None
            found = validate_records(records, rschema, schema)
            if previous is not None:
                found += compare_previous(records, previous) + password_warnings(records)
            for line in found:
                print(f"  FAIL  {_without_secrets(line)}")
            if found:
                return 1
            for line in password_warnings(records):  # with --previous each is a finding above
                print(f"  warn  {_without_secrets(line)}")
            kept = f", keeping every run of {shown(args.previous)}" if previous is not None else ""
            print(f"  ok    {shown(args.records)} is a valid records file under {shown(records_schema_path)} and "
                  f"{shown(schema_path)}{kept}")
            return 0
        if args.check_method:
            found = check_method(schema, read_text(Path(args.method), "method"),
                                 read_text(Path(args.audit_prompt), "audit prompt"))
            for line in found:
                print(f"  FAIL  {_without_secrets(line)}")
            if found:
                return 1
            print(f"  ok    the schema's enums match the lists extracted from {shown(args.method)} and {shown(args.audit_prompt)}")
            return 0
        if not args.report:
            print("  FAIL  no report named; usage: validate_report.py REPORT [--schema PATH], or 1 of "
                  "--check-method, --records FILE, --records-folder DIR and --check-records-schema")
            return 2
        report = read_json(Path(args.report), "report")
    except InputError as exc:
        print(f"  FAIL  {_without_secrets(str(exc))}")
        return 2
    found = validate(report, schema)
    for line in found:
        print(f"  FAIL  {_without_secrets(line)}")
    if found:
        return 1
    print(f"  ok    {shown(args.report)} is a valid report under {shown(schema_path)} (schema_version {SCHEMA_VERSION})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
