"""Attach performance-based interactions to the exam 1 project questions."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PBQ = {
    "sy0701-pr-018": {
        "kind": "match",
        "instruction": "Sort each item by whether it is enough to approve sending customer data to this vendor.",
        "bins": [
            {"id": "required", "label": "Required before any customer data is sent"},
            {"id": "not-enough", "label": "Not enough on its own"},
        ],
        "items": [
            {"id": "soc", "text": "A current independent assurance report, such as a SOC 2", "bin": "required"},
            {"id": "where", "text": "A statement of where the customer data will be stored", "bin": "required"},
            {"id": "breach", "text": "A commitment for how and when the vendor reports a breach", "bin": "required"},
            {"id": "dpa", "text": "A data-processing agreement", "bin": "required"},
            {"id": "brochure", "text": "The one-page brochure", "bin": "not-enough"},
            {"id": "click", "text": "The click-through order form with no security terms", "bin": "not-enough"},
        ],
    },
    "sy0701-pr-014": {
        "kind": "match",
        "instruction": "Build the replacement for the shared root password. Put each practice in the column that fits.",
        "bins": [
            {"id": "use", "label": "Use this"},
            {"id": "remove", "label": "Remove this"},
        ],
        "items": [
            {"id": "named", "text": "A named account for each administrator", "bin": "use"},
            {"id": "vault", "text": "A vault checkout that requires MFA and expires", "bin": "use"},
            {"id": "log", "text": "A session log that names the person who used the privilege", "bin": "use"},
            {"id": "shared", "text": "One shared root password stored on the wiki", "bin": "remove"},
            {"id": "any", "text": "Using that password from any workstation, with no record of who typed it", "bin": "remove"},
        ],
    },
    "sy0701-pr-010": {
        "kind": "match",
        "instruction": "Decide what happens to this image before the server is reachable from the internet.",
        "bins": [
            {"id": "before", "label": "Do this before exposure"},
            {"id": "leave", "label": "Reject this"},
        ],
        "items": [
            {"id": "named", "text": "Replace the shared root password with named accounts", "bin": "before"},
            {"id": "packages", "text": "Remove packages and services this server does not need", "bin": "before"},
            {"id": "patch", "text": "Apply current patches", "bin": "before"},
            {"id": "fw", "text": "Turn on a host firewall that allows only the published service", "bin": "before"},
            {"id": "logs", "text": "Send logs to a central store", "bin": "before"},
            {"id": "all", "text": "Keep every package the generic image included", "bin": "leave"},
            {"id": "root", "text": "Keep the shared root password", "bin": "leave"},
        ],
    },
    "sy0701-pr-020": {
        "kind": "match",
        "instruction": "Choose the 30-day response. Do not name the people who entered credentials.",
        "bins": [
            {"id": "do", "label": "Do this"},
            {"id": "dont", "label": "Do not do this"},
        ],
        "items": [
            {"id": "coach", "text": "Coach the three employees in private and leave the password resets in place", "bin": "do"},
            {"id": "remind", "text": "Remind the company how to report a suspicious message, without names", "bin": "do"},
            {"id": "sim", "text": "Run a phishing simulation and measure how many people report it", "bin": "do"},
            {"id": "names", "text": "Email the company the names of the three people who entered credentials", "bin": "dont"},
        ],
    },
    "sy0701-pr-019": {
        "kind": "order",
        "instruction": "Put the handling of the restore finding in order, from the first action to the last.",
        "steps": [
            {"id": "owner", "text": "Assign the finding to an owner"},
            {"id": "date", "text": "Set a due date"},
            {"id": "evidence", "text": "Require evidence of a successful restore test"},
            {"id": "open", "text": "Keep the finding open until that evidence is attached"},
        ],
    },
    "sy0701-pr-003": {
        "kind": "order",
        "instruction": "Order the response. The employee's action comes before the team's cleanup.",
        "steps": [
            {"id": "report", "text": "The employee reports the message and does not open the link"},
            {"id": "block", "text": "Block the lookalike domain"},
            {"id": "purge", "text": "Search the mail logs and remove the remaining copies"},
            {"id": "reset", "text": "Reset and review any account that submitted credentials"},
        ],
    },
    "sy0701-pr-013": {
        "kind": "match",
        "instruction": "Match each control to the job it does for forged mail from your domain.",
        "bins": [
            {"id": "spf", "label": "Publish the servers allowed to send your domain"},
            {"id": "dkim", "label": "Sign messages so receivers can detect a change"},
            {"id": "dmarc", "label": "Tell receivers what to do when those checks fail"},
            {"id": "no", "label": "Not something you can deploy in DNS"},
        ],
        "items": [
            {"id": "spf", "text": "SPF", "bin": "spf"},
            {"id": "dkim", "text": "DKIM", "bin": "dkim"},
            {"id": "dmarc", "text": "DMARC", "bin": "dmarc"},
            {"id": "client", "text": "Ask every customer to install a new mail program", "bin": "no"},
        ],
    },
    "sy0701-pr-015": {
        "kind": "order",
        "instruction": "Order the response. Users do not get the server back until the earlier steps are done.",
        "steps": [
            {"id": "isolate", "text": "Isolate the file server from the network"},
            {"id": "scope", "text": "Check whether the same activity reached other hosts"},
            {"id": "restore", "text": "Restore the shares from a known-good backup"},
            {"id": "return", "text": "Return the server to users"},
        ],
    },
    "sy0701-pr-017": {
        "kind": "blanks",
        "instruction": "Compute the loss figures, then decide. Current ALE is single loss expectancy times the annualized rate. The control cuts that rate in half.",
        "blanks": [
            {"id": "ale", "label": "Current ALE, in dollars", "mode": "money", "accept": ["20000"]},
            {"id": "residual", "label": "Residual ALE after the control, in dollars", "mode": "money", "accept": ["10000"]},
            {"id": "decision", "label": "Is the $15,000 control justified on cost? Yes or no", "mode": "yesno", "accept": ["no"]},
        ],
    },
    "sy0701-pr-007": {
        "kind": "network",
        "instruction": "Place the web servers and the database, then set the firewall. The database must not be reachable from the internet.",
        "zones": [
            {"id": "dmz", "label": "DMZ"},
            {"id": "internal", "label": "Internal network"},
        ],
        "nodes": [
            {"id": "web", "text": "Public web servers", "zone": "dmz"},
            {"id": "db", "text": "Customer account database", "zone": "internal"},
        ],
        "rules": [
            {"id": "in-web", "label": "Internet → web servers, TCP 443", "answer": "allow"},
            {"id": "in-db", "label": "Internet → database, any port", "answer": "deny"},
            {"id": "web-db", "label": "Web servers → database, TCP 5432", "answer": "allow"},
            {"id": "other-db", "label": "Other internal hosts → database", "answer": "deny"},
        ],
    },
    "sy0701-pr-005": {
        "kind": "terminal",
        "instruction": "Confirm the unexpected connection, then contain the host. Reimaging is not the first command.",
        "prompt": "analyst@soc:~$",
        "unknown": "command not found. Type help.",
        "require": [
            {"id": "look", "pattern": r"^(netstat|ss)\b", "label": "Inspect connections with netstat or ss"},
            {"id": "isolate", "pattern": r"^isolate\b", "label": "Isolate the host"},
        ],
        "responses": [
            {"pattern": r"^help$", "output": "Commands: netstat, ss, ps, ping, nmap, isolate"},
            {"pattern": r"^(netstat|ss)\b", "output": "TCP 10.1.4.20:49822  203.0.113.50:443  ESTABLISHED  user=finance  started=02:10"},
            {"pattern": r"^ps\b", "output": "finance  4412  /tmp/.upd   started 02:10"},
            {"pattern": r"^ping\b", "output": "64 bytes from 203.0.113.50: icmp_seq=1 time=18 ms"},
            {"pattern": r"^nmap\b", "output": "10.1.4.20 has an outbound session. nmap does not name the account. Use netstat or ss."},
            {"pattern": r"^isolate\b", "output": "10.1.4.20 is isolated from the network. The disk was left intact."},
            {"pattern": r"^(reimage|shutdown|wipe)\b", "output": "Refused. That destroys the live state before the host is contained."},
        ],
    },
    "sy0701-pr-009": {
        "kind": "match",
        "instruction": "Match each copy to the objective it meets or misses. RPO is 15 minutes. RTO is 4 hours.",
        "bins": [
            {"id": "rpo", "label": "Misses the 15-minute RPO"},
            {"id": "site", "label": "Lost if the database server is lost"},
            {"id": "meet", "label": "Meets the RPO and survives loss of that server"},
            {"id": "rto", "label": "The test that the 4-hour RTO is real"},
        ],
        "items": [
            {"id": "nightly", "text": "A full backup taken once a night at 01:00", "bin": "rpo"},
            {"id": "same", "text": "The only copy, stored on the order database server", "bin": "site"},
            {"id": "ship", "text": "A copy taken at least every 15 minutes and stored on another system", "bin": "meet"},
            {"id": "test", "text": "A restore exercise timed against 4 hours", "bin": "rto"},
        ],
    },
    "sy0701-pr-002": {
        "kind": "match",
        "instruction": "Compare today with the target. Sort the name of the work and each fact.",
        "bins": [
            {"id": "name", "label": "Name of this work"},
            {"id": "gap", "label": "A gap against the target"},
            {"id": "skip", "label": "Does not belong in the result"},
        ],
        "items": [
            {"id": "name", "text": "Gap analysis", "bin": "name"},
            {"id": "mfa", "text": "Half of the administrator accounts still use only a password", "bin": "gap"},
            {"id": "patch", "text": "Two internet-facing servers are 60 days behind on patches", "bin": "gap"},
            {"id": "skip", "text": "Report that the target is already met, with no comparison", "bin": "skip"},
        ],
    },
    "sy0701-pr-006": {
        "kind": "network",
        "instruction": "Place each system in its own zone, then set the paths between them.",
        "zones": [
            {"id": "guest", "label": "Guest"},
            {"id": "pos", "label": "Point of sale"},
            {"id": "finance", "label": "Finance"},
        ],
        "nodes": [
            {"id": "phones", "text": "Guest phones", "zone": "guest"},
            {"id": "pos", "text": "Point-of-sale terminals", "zone": "pos"},
            {"id": "files", "text": "Finance file share", "zone": "finance"},
        ],
        "rules": [
            {"id": "g-pos", "label": "Guest → point of sale", "answer": "deny"},
            {"id": "g-fin", "label": "Guest → finance", "answer": "deny"},
            {"id": "pos-fin", "label": "Point of sale → finance", "answer": "deny"},
            {"id": "pos-pay", "label": "Point of sale → its payment processor", "answer": "allow"},
        ],
    },
    "sy0701-pr-001": {
        "kind": "match",
        "instruction": "Classify each control by its category and its type.",
        "bins": [
            {"id": "md", "label": "Managerial, directive"},
            {"id": "tp", "label": "Technical, preventive"},
            {"id": "op", "label": "Operational, preventive"},
            {"id": "pp", "label": "Physical, preventive"},
            {"id": "td", "label": "Technical, detective"},
            {"id": "tc", "label": "Technical, corrective"},
        ],
        "items": [
            {"id": "aup", "text": "Written acceptable-use policy", "bin": "md"},
            {"id": "fw", "text": "Firewall rule that blocks inbound administration", "bin": "tp"},
            {"id": "guard", "text": "Guard who checks badges", "bin": "op"},
            {"id": "bollard", "text": "Bollard in front of the loading dock", "bin": "pp"},
            {"id": "alert", "text": "Log alert after repeated failed logins", "bin": "td"},
            {"id": "backup", "text": "Restored backup after a server is wiped", "bin": "tc"},
        ],
    },
    "sy0701-pr-012": {
        "kind": "order",
        "instruction": "Order the decision. Do not reset the password before you know the session is unauthorized.",
        "steps": [
            {"id": "compare", "text": "Compare the identity alert with the VPN logs"},
            {"id": "explain", "text": "Decide whether the second country is the company VPN exit"},
            {"id": "revoke", "text": "If the VPN does not explain the session, revoke it"},
            {"id": "reset", "text": "Reset the credential only after the session is treated as unauthorized"},
        ],
    },
    "sy0701-pr-004": {
        "kind": "match",
        "instruction": "Name each Monday pattern, and match it to the control that fits it.",
        "bins": [
            {"id": "brute", "label": "Brute force"},
            {"id": "spray", "label": "Password spraying"},
            {"id": "brute-ctl", "label": "Control for brute force"},
            {"id": "spray-ctl", "label": "Control for password spraying"},
        ],
        "items": [
            {"id": "p1", "text": "jsmith failed 4,000 times in ten minutes from one address", "bin": "brute"},
            {"id": "p2", "text": "800 accounts each failed once, all with the same password", "bin": "spray"},
            {"id": "c1", "text": "Lock or slow repeated guesses against one account", "bin": "brute-ctl"},
            {"id": "c2", "text": "Alert when many accounts fail the same password, and require MFA", "bin": "spray-ctl"},
        ],
    },
    "sy0701-pr-011": {
        "kind": "order",
        "instruction": "Order the findings from first to fix to last.",
        "steps": [
            {"id": "inet", "text": "Critical remote-code flaw on the internet-facing server"},
            {"id": "lab", "text": "Critical flaw on the lab server with no path to production"},
            {"id": "printer", "text": "Low-severity information leak on the internal printer"},
        ],
    },
    "sy0701-pr-008": {
        "kind": "match",
        "instruction": "Classify each item. The two that are not public stay with people who need them for their job.",
        "bins": [
            {"id": "public", "label": "Public"},
            {"id": "phi", "label": "Protected health information"},
            {"id": "prop", "label": "Proprietary"},
        ],
        "items": [
            {"id": "press", "text": "Press release already posted on the website", "bin": "public"},
            {"id": "dx", "text": "A patient's diagnosis with their name", "bin": "phi"},
            {"id": "formula", "text": "Unpublished product formula, known only inside the company", "bin": "prop"},
        ],
    },
    "sy0701-pr-016": {
        "kind": "match",
        "instruction": "Match each gap to the document that fills it.",
        "bins": [
            {"id": "policy", "label": "Policy"},
            {"id": "standard", "label": "Standard"},
            {"id": "procedure", "label": "Procedure"},
            {"id": "no", "label": "Not a substitute for the three documents"},
        ],
        "items": [
            {"id": "policy", "text": "Managers state that backups are required", "bin": "policy"},
            {"id": "standard", "text": "Production databases must be recoverable within 4 hours", "bin": "standard"},
            {"id": "procedure", "text": "Operators have written restore steps", "bin": "procedure"},
            {"id": "blob", "text": "One unlabeled file that tries to be all three", "bin": "no"},
        ],
    },
}


def attach(path: Path, questions_key: str | None) -> int:
    payload = json.loads(path.read_text(encoding="utf-8"))
    questions = payload if questions_key is None else payload[questions_key]
    updated = 0
    for question in questions:
        spec = PBQ.get(question.get("id"))
        if not spec:
            continue
        question["pbq"] = spec
        updated += 1
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return updated


def main() -> None:
    version = attach(ROOT / "versions" / "sy0-701-v1.json", "questions")
    bank = attach(ROOT / "bank.json", None)
    print(f"version {version} bank {bank} defined {len(PBQ)}")
    if version != len(PBQ) or bank != len(PBQ):
        raise SystemExit("not every performance question was found")


if __name__ == "__main__":
    main()
