"""Domain 5 hard questions."""

def extend(M, P):
    import pool_d5_projects

    def add(obj, topic, key, ans, stem, a, b, c, d, why):
        M(obj, topic, key, ans, stem, [a, b, c, d], why)

    add("5.1", "Governance", "h-policy-is-intent", "A",
        "Executives state that customer data must be protected and that violations have consequences. The document has no settings and no click-path. What is it?",
        "A policy", "A procedure", "A baseline checklist", "A runbook",
        "A policy is management intent. Settings and click-paths are standards and procedures.")
    add("5.1", "Governance", "h-standard-is-mandatory-detail", "B",
        "A document says every laptop must use full-disk encryption with a named product and a key escrow process. It does not tell the technician which buttons to click. What is it?",
        "A guideline", "A standard", "A press release", "A playbook of clicks",
        "A standard is a mandatory specific requirement. The clicks belong in a procedure.")
    add("5.1", "Governance", "h-guideline-is-optional", "C",
        "A document recommends a passphrase style and says teams may choose another method if they document why. What is it?",
        "A policy that cannot be deviated from", "A standard with no exceptions", "A guideline", "A law",
        "Guidelines are recommended practice. Standards are the ones you do not skip without a formal exception.")
    add("5.1", "Governance", "h-procedure-is-clicks", "D",
        "The help desk has a document that lists each click to disable an account, in order, with screenshots. What is it?",
        "A policy", "A standard", "A guideline", "A procedure",
        "A procedure is the step-by-step. The obligation to disable the account lives higher up.")
    add("5.1", "Due care", "h-due-care-versus-diligence", "A",
        "Leadership investigated which controls a prudent organization would use, then failed to operate the ones they chose. Which duty did the investigation meet, and which did operations miss?",
        "Diligence was the investigation. Care is operating the controls", "Care was the investigation. Diligence is optional", "Both words mean the same step", "Neither applies to security",
        "Due diligence is the investigation and selection. Due care is doing the thing you selected.")
    add("5.1", "Roles", "h-controller-decides-purpose", "B",
        "A company decides why personal data is collected and which vendor may process it. The vendor only hosts the system. Which role is the company?",
        "Processor", "Controller", "Custodian only", "A data subject",
        "The controller decides purposes and means. The processor acts for the controller.")
    add("5.1", "Roles", "h-processor-follows-instructions", "C",
        "A vendor stores data only under a contract that says what they may do with it, and they do not decide new uses. Which role is the vendor?",
        "Controller", "Data subject", "Processor", "Owner of the customer's purposes",
        "A processor follows the controller's instructions. Deciding new uses would make them a controller.")
    add("5.1", "Roles", "h-custodian-operates", "D",
        "A backup operator stores and restores systems according to rules the data owner set. The operator does not decide the classification. Which role is the operator?",
        "Data owner", "Controller of purpose", "Data subject", "Custodian",
        "The custodian handles the data. The owner decides the classification and who may have it.")
    add("5.1", "Roles", "h-steward-quality", "A",
        "Someone is accountable for whether the customer address field is accurate and still means what the business thinks it means. They do not own the security classification. Which role is closest?",
        "Data steward", "Data subject", "A processor in another company", "A custodian of tapes only",
        "Stewards look after quality and meaning. Owners look after classification and access decisions.")
    add("5.1", "DPO", "h-dpo-oversees-privacy", "B",
        "A person monitors how the organization handles personal data, advises leadership, and is not the one who sets sales targets for using that data. Which role is that?",
        "The sales owner", "A data protection officer or privacy lead", "The processor's receptionist", "The data subject",
        "A privacy lead oversees the program. They are not the business owner trying to exploit the data.")
    add("5.1", "Governance", "h-exception-to-standard", "C",
        "A standard says all admin access uses a hardware key. One legacy app cannot. Which handling is legitimate?",
        "Ignore the standard silently", "Rewrite the standard in a chat message", "A documented exception with an owner, a compensating control, and an end date", "Give everyone the exception",
        "Standards can have exceptions. Silent drift is not an exception.")
    add("5.1", "Governance", "h-policy-without-standard", "A",
        "A policy says 'be secure' and no standard defines encryption or logging. Auditors ask how you would know if the policy is met. What is missing?",
        "Measurable standards under the policy", "A longer slogan", "A second copy of the same sentence", "A procedure for making coffee",
        "Policies that cannot be tested are not operating. Standards make them testable.")
    add("5.2", "ALE", "h-sle-is-one-event", "B",
        "A single outage costs $40,000 in lost orders and $10,000 in response. It is expected twice a year. Which figure is the single loss expectancy?",
        "$100,000", "$50,000", "$80,000", "$10,000",
        "SLE is the cost of one event: 40,000 plus 10,000. ALE multiplies by how often it happens.")
    add("5.2", "ALE", "h-ale-two-per-year", "D",
        "SLE is $50,000 and the event is expected twice a year. What is ALE?",
        "$25,000", "$50,000", "$52,000", "$100,000",
        "ALE is SLE times ARO. Two times 50,000 is 100,000.")
    add("5.2", "ARO", "h-aro-from-history", "C",
        "A warehouse flood has happened about once every four years. Which ARO is the best fit for a quantitative register?",
        "4", "0", "0.25", "40",
        "Once every four years is an annualized rate of 0.25.")
    add("5.2", "EF", "h-exposure-factor", "A",
        "An asset is worth $200,000. A fire is expected to destroy about a quarter of its value. Which exposure factor matches?",
        "0.25", "4", "$200,000", "$50,000 as a factor rather than a loss",
        "Exposure factor is the fraction of the asset lost in one event. The dollar loss is SLE, which would be 50,000.")
    add("5.2", "Qualitative", "h-qual-when-no-dollars", "B",
        "A risk committee has no reliable dollar value for reputation harm and ranks it high, medium, or low. Which method is that?",
        "Quantitative", "Qualitative", "ALE", "A penetration test",
        "Qualitative uses ranks when you cannot honestly price the harm.")
    add("5.2", "Quantitative", "h-quant-needs-numbers", "D",
        "Leadership wants to compare a control's price with the loss it removes, in dollars. Which analysis do they need?",
        "A color ranking with no dollars", "A tabletop", "A slogan", "Quantitative analysis",
        "A cost comparison needs numbers. Qualitative ranks cannot say the control costs more than the loss.")
    add("5.2", "Strategies", "h-avoid", "C",
        "A company stops offering a product line because the data it requires cannot be protected at an acceptable cost. Which strategy is that?",
        "Mitigate", "Transfer", "Avoid", "Accept",
        "Avoidance stops the activity. Mitigation would keep the activity and add a control.")
    add("5.2", "Strategies", "h-accept", "A",
        "A low risk costs more to fix than it can cost in a year, and leadership records that they will live with it, with a review date. Which strategy is that?",
        "Accept", "Transfer", "Avoid", "A secret third option with no record",
        "Acceptance is a recorded decision to live with a risk. No record is not acceptance.")
    add("5.2", "Strategies", "h-mitigate", "B",
        "A company keeps the service and adds monitoring and a patch program so the likely loss falls. Which strategy is that?",
        "Avoid", "Mitigate", "Transfer", "Ignore",
        "Mitigation keeps the activity and reduces the risk with a control.")
    add("5.2", "Register", "h-register-fields", "D",
        "A risk register lists a risk with no owner and no treatment. Auditors ask who is moving it. What is missing besides the treatment?",
        "A longer description only", "A color", "A logo", "An owner",
        "A risk without an owner is a paragraph. Someone has to be accountable for the treatment.")
    add("5.2", "Appetite", "h-appetite-versus-tolerance", "C",
        "The board says it will not take risks that could stop payments for a day. A single team then accepts a change that can stop payments for a day. What did the team exceed?",
        "A suggestion", "A penetration-test scope", "The stated risk appetite", "A backup window that was longer",
        "Appetite is the level the organization is willing to take. A team does not get to redraw it for one change.")
    add("5.2", "BIA", "h-bia-finds-critical-functions", "A",
        "A study lists which business functions must return first after a disaster and how long each can be down. What study is that?",
        "A business impact analysis", "A vulnerability scan", "A penetration test", "A code review",
        "A BIA identifies critical functions and the impact of their loss over time. It is not a scan.")
    add("5.2", "BIA", "h-mtd", "B",
        "A function can be down for 8 hours before the harm becomes unacceptable, even if the recovery team thinks they could take longer. What is the 8 hours?",
        "MTBF", "The maximum tolerable downtime", "A certificate lifetime", "ARO",
        "Maximum tolerable downtime is the business limit. It is not how long the last restore happened to take.")
    add("5.2", "Control cost", "h-control-costs-more-than-ale", "D",
        "ALE is $8,000. A proposed control costs $30,000 a year and removes half the risk. On cost alone, what is the honest result?",
        "Buy it because any reduction is worth any price", "The control is free", "ALE is the control cost", "The control costs more than the loss it removes, so it is not justified on cost alone",
        "Half of 8,000 is 4,000 of benefit against 30,000 of cost. Cost alone says no.")
    add("5.3", "Vendors", "h-questionnaire-is-not-proof", "A",
        "A vendor returns a security questionnaire with every answer 'yes' and no evidence. What do you have?",
        "A claim, not evidence", "A SOC 2 report", "A penetration test", "Proof the answers are true",
        "A questionnaire is what they say. Evidence is a report, a test, or a contractual right to look.")
    add("5.3", "SOC", "h-soc2-type2", "B",
        "You want to know whether a vendor's controls operated effectively over a period, not only whether they were designed. Which report fits better?",
        "A Type 1 report, which is a point-in-time design", "A Type 2 report, which covers operating effectiveness over a period", "A marketing brochure", "An NDA",
        "Type 2 looks at whether the controls worked over time. Type 1 is closer to design at a moment.")
    add("5.3", "Right to audit", "h-right-to-audit-when-no-report", "C",
        "A vendor has no current independent report and refuses to let you assess them, while holding your customer list. Which contractual gap is that?",
        "A missing lunch menu", "A missing banner", "No right to audit and no substitute assurance", "A missing password length",
        "If you cannot see a report and cannot look, you cannot assess the holder of your data.")
    add("5.3", "Agreements", "h-sla-is-service-level", "A",
        "A contract says the service will be available 99.9 percent of the time and incidents will be answered within an hour. Which document is that clause typical of?",
        "A service-level agreement", "A non-disclosure agreement", "A memorandum that has no service targets", "A job description",
        "SLAs set service targets such as uptime and response. NDAs set secrecy.")
    add("5.3", "Agreements", "h-nda-is-secrecy", "D",
        "Two companies want to talk about a merger and need to keep the conversation secret. They do not yet need a statement of work. Which agreement fits first?",
        "An SLA for a system that does not exist", "A penetration-test rules document", "A baseline", "A non-disclosure agreement",
        "An NDA covers confidentiality of the conversation. An SOW would define work you have not scoped.")
    add("5.3", "Agreements", "h-msa-then-sow", "B",
        "A company expects many projects with the same vendor and does not want to renegotiate liability and security terms every time. Which structure fits?",
        "A new unrelated contract with no security terms each week", "A master agreement plus a statement of work for each project", "Only an NDA", "A handshake",
        "The master holds the standing terms. Each SOW holds the specific work.")
    add("5.3", "Agreements", "h-mou-is-softer", "C",
        "Two public agencies write down how they will cooperate. The document is real but less formal than a commercial contract with damages. Which label fits?",
        "A strict SLA with credits", "A purchase order for hardware", "A memorandum of understanding", "A warrant",
        "An MOU records intent and cooperation and is often less enforceable than a commercial contract.")
    add("5.3", "Fourth party", "h-subprocessor", "A",
        "Your processor hires another company to store the backups, and you did not know. Which risk is that?",
        "A subprocessor or fourth party you did not approve", "A first-party risk only", "An internal audit", "A tabletop",
        "Your vendor's vendor still holds your data. Contracts usually require you to know and approve that.")
    add("5.3", "Offboarding vendor", "h-vendor-exit", "D",
        "A contract ends next month. The vendor still has production data and accounts into your network. What has to be true on the end date?",
        "The data stays as a courtesy", "The accounts remain so they can help informally", "You trust them to delete when they remember", "Data is returned or deleted, accounts are removed, and you get evidence",
        "Exit is part of the risk. Informal leftovers are still access.")
    add("5.3", "Concentration", "h-one-vendor-many-services", "B",
        "One vendor runs your identity, your mail, and your file storage. A one-day outage of that vendor stops the company. What risk is that, beyond a normal outage?",
        "A diversified supplier base", "Concentration risk", "A cold site you already have", "No risk if the vendor is large",
        "Concentration means one failure takes many functions. Size does not remove it.")
    add("5.4", "Privacy", "h-purpose-limitation", "C",
        "Data collected for payroll is later sold to a marketing partner. Employees were told it was for payroll. Which principle failed?",
        "Availability", "Encryption", "Purpose limitation", "RAID",
        "Purpose limitation means you use personal data for the reason you collected it, not a new one you found later.")
    add("5.4", "Privacy", "h-data-subject-access", "A",
        "A person asks for a copy of the personal data you hold about them and which vendors received it. Which kind of request is that?",
        "A data-subject access request", "A penetration test", "A change freeze", "A ransom",
        "Access requests are a privacy right. They are not optional customer service.")
    add("5.4", "Privacy", "h-erasure", "D",
        "A former customer asks you to delete their account data. A legal hold covers a different dispute that does not include them. What do you do with their data?",
        "Keep it forever because deletion is hard", "Delete the held records too", "Refuse all deletions this year", "Delete their data. The hold does not cover them",
        "Erasure applies unless a real exception, such as a hold on that person, says otherwise.")
    add("5.4", "Consequences", "h-fines-and-orders", "B",
        "A regulator can fine the company and order it to stop processing. Which kind of consequence is that, beyond losing customers?",
        "Only a reputational blog post", "A legal and regulatory consequence", "A purely technical CVE", "A change window",
        "Regulators impose fines and orders. Reputation is additional, not the only consequence.")
    add("5.4", "Breach notice", "h-clock-starts", "C",
        "You confirmed personal data was taken yesterday. A rule gives you 72 hours to notify a regulator. When did the clock start?",
        "When the press calls", "When the perfect report is done", "When you became aware of the breach", "When the attacker sends a thank-you note",
        "Notice clocks run from awareness, not from comfort.")
    add("5.4", "Privacy vs security", "h-encrypted-and-misused", "A",
        "A database is encrypted and backed up, and the company still uses the data for a purpose the people were never told about. What remains wrong?",
        "The purpose. Encryption did not make the new use lawful", "Nothing. Encryption is privacy", "The backup", "The key length",
        "Security controls do not replace a lawful purpose.")
    add("5.4", "Minimization", "h-collect-id-for-newsletter", "B",
        "A newsletter form requires a national ID. The only use is email. Which principle says to remove the ID?",
        "Maximize collection", "Data minimization", "Hot-site design", "Load balancing",
        "You do not collect identity documents to send a newsletter.")
    add("5.4", "Retention", "h-keep-no-longer", "D",
        "A recording is kept for seven years because the disk is large. The rule says 90 days. What wins?",
        "The disk size", "The administrator's preference", "The backup vendor's default", "The 90-day rule",
        "Retention limits are duties. Spare disk is not a legal basis.")
    add("5.4", "Consent", "h-consent-specific", "C",
        "A checkbox says 'we may do anything with your data' and is required to buy a sandwich. Why is that weak consent?",
        "Checkboxes are always valid", "Sandwiches are personal data", "It is not specific, and it is bundled into a purchase that does not need that scope", "Consent cannot be written",
        "Consent has to be specific and freely tied to the purpose. A blanket checkbox to buy lunch is not that.")
    add("5.5", "Audits", "h-external-is-independent", "A",
        "A firm that does not run your controls reviews whether you follow your own standard and issues a report to the board. Which audit is that?",
        "External", "Internal, because they entered the building", "A penetration test by definition", "A tabletop",
        "External means independent of the team that operates the control. Walking into the building does not make them internal.")
    add("5.5", "Internal audit", "h-internal-still-independent", "B",
        "Your own audit staff report to the board, not to the operations manager whose controls they review. Why does the reporting line matter?",
        "It does not", "Independence. Audit that reports to the person being audited is not independent", "It makes them a penetration test", "It removes the need for evidence",
        "Internal audit can be independent if it does not report to the operation it reviews.")
    add("5.5", "Attestation", "h-attestation-is-the-opinion", "D",
        "A third party examines controls and states whether they meet a defined set of criteria. What is that statement?",
        "A vulnerability scan", "A tabletop", "A backup log", "An attestation",
        "An attestation is an independent conclusion about controls, not a scan and not a meeting.")
    add("5.5", "Findings", "h-severity-of-finding", "C",
        "An audit finding says backups are untested. Operations agrees and does nothing. What is the residual state?",
        "The finding is closed because everyone agrees", "Agreement is remediation", "The finding is still open until the test happens", "Audits cannot require action",
        "Agreement without a change leaves the finding open.")
    add("5.5", "Pen test vs audit", "h-pentest-not-opinion", "A",
        "A penetration test report lists exploited paths. An audit report says whether the access-review control operated. Which statement is right?",
        "The test shows what could be broken. The audit opines on a control. They are not substitutes", "They are the same document", "The audit exploits production", "The test is a legal opinion",
        "A test is an attack simulation. An audit is an examination of a control. You often want both.")
    add("5.5", "Sampling", "h-sample-can-miss", "B",
        "An auditor samples 25 of 2,000 access reviews and finds them done. Why is that not proof the other 1,975 happened?",
        "Samples are complete censuses", "A sample supports a conclusion with a risk of missing failures. It is not a census", "Access reviews cannot be sampled", "25 is always 100 percent",
        "Sampling is a method with a limit. It is not a claim you looked at every review.")
    add("5.5", "Evidence", "h-inquiry-alone", "D",
        "A control owner says reviews happen. The auditor finds no tickets and no signed reviews. What is the evidence problem?",
        "The statement is sufficient", "Verbal assurance is the strongest evidence", "Missing tickets prove the control is perfect", "Inquiry without records is weak evidence",
        "People can be wrong or optimistic. Records are how the claim is tested.")
    add("5.6", "Awareness", "h-metrics-not-attendance", "C",
        "Every employee signed an attendance sheet. Click rates on phishing tests did not change. What did the sheet fail to measure?",
        "Attendance", "The existence of a room", "Whether behavior changed", "The date",
        "Attendance is not behavior. The phishing test is closer to the outcome you care about.")
    add("5.6", "Role-based", "h-developers-get-different-training", "A",
        "Developers ship code and finance staff move money. They receive the same poster. Which improvement matches the risk?",
        "Role-based training. Developers get secure-coding content and finance gets payment-fraud content", "A second identical poster", "No training for finance", "Training only after an incident, and the same slides",
        "Awareness should match what the person can actually do wrong.")
    add("5.6", "Report culture", "h-no-punish-report", "B",
        "People who report phishing are joked about in the all-hands. Reporting drops. What did the joke cost?",
        "Nothing. Humor is a control", "The reporting channel. People will not call if calling is punishment", "A firewall", "A certificate",
        "If reporting is punished, you go blind. The channel is the control.")
    add("5.6", "Anomalous", "h-report-not-investigate", "D",
        "A staff member sees a colleague's account sending files at midnight and starts reading that colleague's mail 'to help security.' What should they have done instead?",
        "Read more mail", "Reset the colleague's password themselves", "Post it publicly", "Report it and stop. Investigation is not their role",
        "Recognition and reporting are the user's job. Investigation creates a second incident.")
    add("5.6", "Phishing sim", "h-sim-not-entrapment-only", "C",
        "A simulated phish is followed by training for people who click, and the metric published to leadership is the report rate, not a list of names. Why publish the rate?",
        "Names are the useful management tool", "Shame is the control", "The rate tells you whether the organization is getting better without turning the exercise into punishment", "Rates cannot be measured",
        "You want behavior change. A wall of names teaches people to hide.")
    add("5.6", "Insider training", "h-recognize-insider-signs", "A",
        "Training for managers includes what to do if someone starts bulk-downloading customer data after giving notice. What is that training for?",
        "Recognizing and escalating insider-risk signals", "Teaching managers to ignore notice periods", "Replacing access reviews", "A penetration test",
        "Managers see the behavior first. The training is to escalate it, not to investigate it themselves.")
    add("5.1", "Board reporting", "h-board-gets-risk-not-cves", "B",
        "The board packet is a list of 400 CVE numbers. Members cannot tell whether payments are at risk. What should the packet lead with?",
        "More CVEs", "The risks to the business, the trend, and the decisions needed", "The scanner logo", "Every open port",
        "Boards decide appetite and resources. A CVE dump does not tell them what decision you need.")
    add("5.2", "Risk statement", "h-risk-statement-shape", "D",
        "Which sentence is a risk rather than a vulnerability?",
        "The server is missing a patch", "The firewall rule is wide", "The password is short", "A missing patch on the payment host could let an outsider take payments down for a day",
        "A vulnerability is the hole. A risk is the hole plus what it can do to the business.")
    add("5.2", "Inherent residual", "h-residual-after-control", "C",
        "Before any control, a risk is rated high. After a control that works, it is rated medium. What is the medium?",
        "Inherent risk", "A new vulnerability", "Residual risk", "Appetite, automatically",
        "Residual risk is what remains after the control. Inherent is the before picture.")
    add("5.3", "Assessment timing", "h-assess-before-data", "A",
        "A team wants to send customer data to a new vendor tomorrow and start the security review next quarter. What is backward?",
        "The review has to happen before the data moves", "Reviews are better after a breach", "Data should move first so the review is realistic", "Vendors are assessed only at renewal if nothing bad happened",
        "You assess before you transfer. Tomorrow is the wrong order.")
    add("5.4", "Inventory", "h-records-of-processing", "B",
        "A regulator asks what personal data you hold, why, and who you share it with. The only answer is 'check the backups.' What program is missing?",
        "A larger backup", "A record of processing or data inventory", "A longer password", "A honeypot",
        "You cannot answer a privacy question from a backup catalog. You need an inventory of processing.")
    add("5.5", "Continuous", "h-audit-is-a-moment", "D",
        "An audit passed in January. In June the control was turned off. Leadership says 'we passed the audit' in November. What is wrong with that sentence?",
        "Nothing. A pass is permanent", "Audits monitor every day", "June cannot happen after January", "A pass was a moment in time. It is not evidence the control is still on",
        "Audits sample a period. They do not freeze the future.")
    add("5.6", "Measure", "h-report-rate", "C",
        "Last quarter 5 percent of people reported the simulated phish. This quarter 40 percent reported it and fewer entered credentials. Which statement is fair?",
        "The program got worse because more people saw the phish", "Attendance must have fallen", "Reporting behavior improved", "Nothing can be concluded from rates",
        "A higher report rate and fewer credentials is the outcome awareness is for.")
    add("5.1", "Policy exception", "h-who-grants-exception", "A",
        "A team wants to skip the encryption standard for a product launch. The team lead approves their own skip. Who should be able to grant an exception to a security standard?",
        "Someone independent of the team benefiting, under a defined process", "The team lead alone", "Any engineer", "The vendor who benefits",
        "Self-approval of an exception is not a control. Independence is.")
    add("5.2", "Transfer limit", "h-insurance-does-not-stop-the-event", "B",
        "Cyber insurance is bought. Leadership says incidents will no longer happen. What did they confuse?",
        "Insurance with a patch", "Transfer of financial impact with removal of the event", "A policy with a procedure", "ALE with a control that stops floods",
        "Insurance pays some costs. It does not patch the system or stop the incident.")
    add("5.3", "SLA credits", "h-credits-are-not-security", "D",
        "A contract offers service credits if uptime is missed and says nothing about breach notice, data location, or audits. Why is that a weak security agreement?",
        "Credits are a full security program", "Uptime is the only security property", "Audits are included by implication", "Credits compensate downtime. They do not govern data protection or your right to assess",
        "An SLA for uptime is not a security exhibit. You still need the data and audit terms.")
    add("5.4", "DPIA", "h-high-risk-processing", "C",
        "A project will monitor employee location continuously. Privacy asks for an assessment of necessity and harm before it launches. What kind of assessment is that?",
        "A vulnerability scan", "A load test", "A privacy impact assessment", "A penetration test of the building",
        "High-risk processing gets a privacy assessment before you build the monitoring, not after the complaints.")
    add("5.5", "Follow-up", "h-retest-audit", "A",
        "An audit finding was 'fixed' by a screenshot of a setting. A later sample shows the setting was reversed. What should the audit program do?",
        "Retest findings after the claimed fix, and not accept a single screenshot as durable", "Close findings on screenshots forever", "Stop sampling", "Blame the screenshot tool",
        "A screenshot is a moment. A retest tells you whether the control stayed fixed.")
    add("5.6", "Executives", "h-exec-training", "B",
        "Executives are the targets of payment fraud and are exempt from the phishing simulations 'because they are busy.' What did you remove?",
        "A low-risk population's training", "Training and measurement for the highest-risk mailboxes", "A firewall", "A backup",
        "The busiest people are often the targets. Exempting them removes the evidence and the practice.")
    add("5.1", "Charter", "h-security-charter", "D",
        "Nobody can say whether security can stop a launch that misses the encryption standard. Arguments restart every launch. What document would settle the authority?",
        "A chat message", "A vendor brochure", "A CVE list", "A charter that says who can accept risk and who can block a launch",
        "Authority that is not written is renegotiated every time. A charter is that writing.")
    add("5.2", "Scenario analysis", "h-scenario-not-ale", "A",
        "A rare event would end the company and has no reliable frequency. A committee still wants to discuss it. Which approach fits better than a fake precise ALE?",
        "A scenario discussion with qualitative impact", "Inventing an ARO of 0.0001 and treating it as measured", "Ignoring it because ALE is hard", "A port scan",
        "When you cannot honestly price the frequency, a scenario is more honest than a precise fiction.")
    add("5.3", "Flow-down", "h-contract-flowdown", "C",
        "Your processor uses a subcontractor. Your contract requires your security terms to apply to subcontractors, and the processor's contract with them has none of those terms. What failed?",
        "Nothing. Subcontractors are out of scope", "The subcontractor's marketing", "Flow-down of the security terms", "Your internal password policy",
        "Flow-down means the obligations follow the data. A missing clause is a hole in the chain.")
    add("5.4", "Breach scope", "h-who-is-affected", "B",
        "You know a file of customers was taken and you do not yet know which rows. Notice rules depend on who was affected. What work has to happen before a precise notice?",
        "Send a notice that names every customer you have ever had, as a shortcut", "Identify the affected people, or document why you cannot yet", "Wait a year", "Delete the file so the question goes away",
        "Notice is about the people affected. Guessing the whole customer base or deleting the evidence are both bad.")
    add("5.5", "Independence", "h-self-review", "D",
        "The person who operates a control also audits it and reports that it is effective. Why is that weak?",
        "Operators are always right", "Audits must be done by vendors only", "Self-review is the strongest evidence", "The auditor is reviewing their own work",
        "Self-review is not independent. Someone who does not operate the control should test it.")
    add("5.6", "Channel", "h-easy-report", "A",
        "Reporting a phish requires a ten-field form and a manager's signature. Almost nobody reports. Which change matches the goal?",
        "A one-step report that is thanked, not punished", "A longer form", "A signature from two managers", "Removing the report button",
        "If reporting is harder than clicking the phish, people will click the phish.")
    add("5.1", "Conflict", "h-security-and-delivery", "C",
        "A product owner is also the only person who can accept security risk for their launch, and they accept every risk on the morning of launch. Where is the conflict?",
        "There is none", "Product owners cannot understand risk", "The person rewarded for launching is the person allowed to accept the risk of launching", "Risk acceptance should happen on the morning of launch by default",
        "Acceptance needs independence from the deadline. The morning of launch is the worst time to be the only approver.")
    add("5.2", "KRI", "h-indicator-not-incident", "B",
        "The number of unpatched critical internet systems is reported every week, before any of them is breached. What kind of number is that?",
        "An incident count", "A key risk indicator", "A penetration-test trophy", "ALE",
        "A KRI is an early signal. It is useful because it moves before the incident.")
    add("5.3", "Data return", "h-exit-evidence", "D",
        "A contract ends and the vendor emails 'we deleted everything' from a personal mailbox. What should you have required?",
        "A personal mailbox statement", "Nothing", "A screenshot of a desktop", "Evidence of deletion or return, and removal of their access, under the contract",
        "An email from a personal mailbox is not evidence of deletion.")
    add("5.4", "Children", "h-extra-protection", "A",
        "A service is aimed at children and collects profiles. Why is 'we use the same privacy notice as for adults' likely insufficient?",
        "Children's data often has extra limits on collection and consent", "Children are not data subjects", "Notices are optional for children", "Encryption is illegal for children's services",
        "Many regimes treat children's data as needing stronger limits, not the adult default.")
    add("5.5", "Scope", "h-audit-scope", "C",
        "An audit of 'access reviews' looks only at VPN accounts and not at the cloud admin roles. Cloud admin is where the last incident was. What is the scope problem?",
        "The audit was too wide", "VPN reviews are useless", "The scope avoided the privileged path that mattered", "Audits cannot include cloud",
        "A narrow scope can be technically neat and still miss the risk. Scope is a decision.")
    add("5.6", "Password training", "h-manager-training", "B",
        "Training tells people to invent complex short passwords and change them weekly. They reuse patterns. Which replacement matches how people actually behave?",
        "Faster forced changes", "Unique long passphrases stored in a manager, changed on suspicion of compromise", "Shared team passwords", "Writing them on a badge",
        "Training that fights human memory creates reuse. Managers and length work with people.")
    add("5.2", "Treatment plan", "h-plan-has-dates", "A",
        "A risk treatment says 'mitigate' and lists no control, no owner, and no date. What is it?",
        "A label, not a plan", "A complete treatment", "A quantitative analysis", "A SOC 2 report",
        "Mitigate is a strategy. A plan names the control, the owner, and the date.")
    add("5.3", "Assessment reuse", "h-old-soc", "D",
        "A SOC report is three years old and the vendor has since changed their architecture. Why is the report weak evidence today?",
        "SOC reports improve with age", "Architecture changes do not matter", "Three years is the recommended freshness", "It describes a system you are no longer buying",
        "Assurance ages. A report about a retired architecture does not describe the current service.")
    add("5.4", "Notice content", "h-notice-what-happened", "C",
        "A notice to affected people says 'an incident occurred' and nothing about what was taken or what they should do. Why is that weak?",
        "Notices should be empty", "People prefer mystery", "People need to know what was exposed and what action to take", "The attacker must approve the text",
        "A notice that does not say what happened does not let anyone protect themselves.")
    add("5.5", "Continuous control", "h-ccm", "B",
        "Instead of one annual sample, a control is tested automatically every day and failures open tickets. What kind of approach is that?",
        "A one-time audit", "Continuous control monitoring", "A penetration test", "A tabletop",
        "Continuous monitoring sees the control fail on Tuesday. An annual sample might not.")
    add("5.1", "RACI", "h-one-accountable", "A",
        "A chart shows four people 'accountable' for the same risk and none of them acts. What is wrong with the chart?",
        "Accountability was split until nobody had it. One person should be accountable", "Four is the required number", "Accountable means informed", "Charts cannot include risks",
        "If everyone is accountable, nobody is. One owner decides.")
    add("5.6", "Sim quality", "h-sim-too-easy", "D",
        "Simulated phish uses a ridiculous sender and a spelling no real attacker would use. Click rates are near zero. Leadership celebrates. What is the measurement problem?",
        "The sim is realistic", "Zero clicks means immunity to real phish", "Easy sims are the best predictor", "The sim does not resemble the attacks you actually receive, so the rate is not evidence",
        "A cartoon phish measures whether people spot cartoons. Real phish is the test.")
    add("5.2", "Opportunity", "h-risk-is-not-only-threat", "C",
        "A team lists only hostile actors as risks and ignores a single data center with no second site. Why is that incomplete?",
        "Only hostile actors are risks", "Availability is not a risk category", "Risk includes loss of availability from a single site, not only attacks", "A second site is a threat actor",
        "A flood or a power loss is a risk. The register is not only a list of attackers.")
    add("5.3", "Right to pen test", "h-vendor-pentest-permission", "A",
        "You want a penetration test of a vendor's service that holds your data. Their contract forbids testing without written permission, and you have not asked. What do you do?",
        "Get written permission or rely on their independent test. Do not test in violation of the contract", "Test anyway because you own the data", "Test from home so it does not count", "Skip permission because the data is yours",
        "Their system is not your range. Permission or their report is the lawful path.")
    add("5.4", "Processor contract", "h-dpa", "B",
        "A vendor will process personal data for you. Legal wants a contract that sets instructions, confidentiality, subprocessors, and deletion. What is that contract commonly called?",
        "An SLA for uptime only", "A data-processing agreement", "A memorandum about parking", "A vulnerability waiver",
        "A data-processing agreement is how a controller binds a processor.")
    add("5.5", "Workpapers", "h-audit-trail-of-audit", "D",
        "An auditor concludes a control failed but keeps no record of the sample. A reviewer cannot see why. What is missing?",
        "A stronger adjective", "A verbal story only", "The right to delete the sample", "Workpapers that show the sample and the evidence",
        "Conclusions without workpapers cannot be reviewed. The sample is the evidence.")
    add("5.6", "Onboarding", "h-before-access", "C",
        "Contractors receive production access on day one and security training on day ninety, if at all. What is the ordering failure?",
        "Training should wait a year", "Access should be anonymous", "Training and the rules arrive after the access they were meant to constrain", "Contractors are exempt from rules",
        "The rules have to show up before the access, or the first ninety days are ungoverned.")
    add("5.1", "Review cycle", "h-policy-review", "A",
        "A policy was approved five years ago and refers to a system you retired. People still cite it. What process lapsed?",
        "Periodic review and update of the policy", "The need for any policy", "Encryption", "A penetration test",
        "Policies age. A review cycle is what keeps them attached to the real system.")
    add("5.2", "Velocity", "h-risk-velocity", "B",
        "Two risks have the same impact. One would take a year to unfold. One would take an hour. Why might the fast one be treated as more urgent?",
        "Speed does not matter", "Velocity. You have less time to react", "The slow one is always worse", "Impact cannot be equal",
        "Velocity is how fast the harm arrives. High velocity shortens the time to respond.")
    add("5.3", "Insurance of vendor", "h-vendor-insurance-limit", "C",
        "A vendor shows a cyber-insurance certificate and no security report. Why is the certificate not a substitute for the report?",
        "Insurance means the controls exist", "A certificate of insurance is a SOC 2", "Insurance may pay the vendor. It does not show how they protect your data", "Reports are less useful than certificates of insurance",
        "You care how your data is handled, not only whether the vendor bought a policy.")
    add("5.4", "Shadow processing", "h-unknown-processing", "D",
        "A team starts using a new tool on personal data and never tells privacy. The inventory is now wrong. What kind of failure is that?",
        "A firewall failure", "A RAID failure", "A successful inventory", "Unregistered processing. The inventory no longer describes what you do",
        "Privacy inventories are only as good as the requirement to register new processing.")
    add("5.5", "Opinion types", "h-qualified-opinion", "A",
        "An auditor reports that controls were effective except for one material area. What kind of conclusion is that?",
        "A qualified opinion", "An unqualified opinion that everything was fine", "A penetration-test trophy", "A policy",
        "Qualified means there is an exception that matters. Unqualified means no material exception was found.")
    add("5.6", "Phishing cadence", "h-not-only-annual", "B",
        "Training happens once a year as a video. Phishing campaigns against the company happen every week. Why is the cadence mismatched?",
        "Annual video is more frequent than weekly attacks", "The training is rarer than the attack, so people do not practice the response they need", "Weekly attacks mean training is unnecessary", "Videos are simulations",
        "Practice has to be in the neighborhood of the threat. A yearly video is not a weekly response.")
    add("5.1", "Accept risk", "h-acceptance-record", "C",
        "A launch proceeds with a known missing control. Six months later nobody can say who allowed it. What record should exist?",
        "None. Launches imply acceptance", "A chat that was deleted", "A written acceptance with the risk, the person, and the date", "A CVE number only",
        "If you cannot find the acceptance, you cannot tell a decision from a miss.")
    add("5.2", "Secondary risk", "h-control-creates-risk", "D",
        "A new logging tool collects full payment data 'so security can see incidents.' The tool is now a second place that stores cards. What is that called?",
        "A free control", "Risk elimination", "A qualitative rank", "A secondary risk created by the control",
        "Controls can create risk. Collecting cards in a logger may be worse than the incident you hoped to see.")
    add("5.3", "Onsite", "h-vendor-onsite-access", "A",
        "A vendor's technician needs a network port in the server room for a one-day repair. The last technician was given a permanent badge. What should this visit get?",
        "A time-limited escorted access that ends the same day", "A permanent badge, because vendors are staff", "The domain-admin password", "An unescorted weekend",
        "Onsite vendor access is a physical and logical risk with an end time.")
    add("5.4", "Marketing", "h-opt-in", "B",
        "A jurisdiction requires people to opt in before you email them marketing. Your form adds everyone who buys a product. Why is that noncompliant?",
        "Buying a product is always marketing consent", "The purchase was not a specific opt-in to marketing", "Opt-in means opt-out", "Receipts are marketing",
        "A purchase is not consent to a new purpose. Opt-in has to be the marketing choice itself.")
    add("5.5", "Surprise", "h-unannounced-control-test", "C",
        "A control is always fixed the week an auditor is scheduled and relaxed after. Which test style is more likely to see the real state?",
        "A test announced months ahead with a preparation window", "A survey of the owner", "An unannounced sample of the period before the announcement", "A test the owner schedules after they clean up",
        "If the control only exists during audits, you have to look at the time they were not expecting you.")
    add("5.6", "Tailgate culture", "h-hold-the-door", "A",
        "People hold doors for anyone in a lanyard because it feels polite. Tailgating is common. What does awareness have to change?",
        "The norm. Politeness is not authorization, and refusing a tailgate is the expected behavior", "Nothing. Culture is not a control", "The color of the lanyard only", "A rule that doors stay propped open",
        "Physical security fails if the social rule is 'always hold the door.'")
    add("5.2", "Heat map", "h-heat-map-limits", "B",
        "A heat map shows many red items and leadership cannot tell which red item can stop payments. What is the limit of the map?",
        "It is a full quantitative analysis", "It hides the business process behind a color", "It replaces a register", "It names owners automatically",
        "Colors without the process and the owner do not tell you what to do on Monday.")
    add("5.3", "Security exhibit", "h-exhibit-not-msa-alone", "D",
        "The master agreement has strong liability terms and no security requirements. Where do the security requirements need to live?",
        "Nowhere. Liability replaces security terms", "In a press release", "Only in the vendor's blog", "In the contract, as specific obligations, not as a hope",
        "Liability pays after a failure. Obligations are how you require the controls.")
    add("5.4", "Accuracy", "h-right-to-correct", "A",
        "A person shows that their stored address is wrong and asks you to fix it. Which privacy principle is that?",
        "Accuracy, or the right to rectification", "A penetration test", "A backup test", "A change freeze",
        "People can require correction of personal data that is wrong. That is not a favor.")
    add("5.1", "Three lines", "h-three-lines", "C",
        "Operations owns the controls. A compliance team monitors them. Internal audit reviews both. Which idea is that?",
        "One person doing all three", "Audit operating the control", "Three lines of accountability", "A single line so it is faster",
        "The people who do the control, the people who monitor it, and the people who independently audit it are different jobs.")
    add("5.6", "Contractor", "h-contractor-same-rules", "B",
        "Contractors are told the security policy does not apply to them because they are not employees. One contractor emails a customer list to a personal account. What failed first?",
        "A technical impossibility", "The scope of the policy. Access came with the rules, employment status did not matter", "The customer's mail server", "Encryption of the policy PDF",
        "If they can reach the data, the rules apply. The badge color is not the control.")
    add("5.2", "Opportunity cost", "h-budget-is-a-choice", "A",
        "The board funds a lobby renovation and declines a second payment site. Payments now have a single site. What did the board actually decide?",
        "To accept the availability risk of one site in exchange for the renovation", "To eliminate the availability risk", "To transfer the risk to the renovation contractor", "To avoid payment processing",
        "A budget is a risk decision. Declining the second site is acceptance whether or not anyone used that word.")
    add("5.5", "Regulatory exam", "h-exam-versus-audit", "D",
        "A government supervisor examines a bank's controls and can impose orders. How is that different from a private firm's voluntary attestation?",
        "They are identical", "The government exam is optional marketing", "The private attestation can fine the bank by itself", "The supervisor has compulsory authority. The private attestation is an engagement you hired",
        "Regulatory exams are not something you shop for. Attestations are engagements.")
    add("5.3", "Escrow code", "h-source-escrow", "B",
        "A critical vendor might go bankrupt. You want the right to obtain the source and run it yourself if they do. What contract tool is that?",
        "An NDA that forbids you from ever seeing the source", "Source-code escrow", "A service credit", "A memorandum about meetings",
        "Escrow holds the source with a third party so you can get it if the vendor fails. An NDA does the opposite.")
    add("5.4", "Logging privacy", "h-monitor-employees-notice", "C",
        "Security wants full keystroke logging of every employee and has not told them or consulted privacy. What is missing besides the tool?",
        "A larger logger", "A reason to skip notice because security is involved", "A lawful basis and notice. Security desire is not automatically a purpose people were given", "A shorter password",
        "Employee monitoring is processing. It needs a basis and a notice, not only a tool.")
    add("5.6", "Spear practice", "h-finance-sim", "A",
        "The only phishing simulations are generic prize messages. The real attacks on finance are fake vendor-bank changes. What should the next simulation be?",
        "A vendor-bank-change message aimed at the people who can pay vendors", "Another prize message", "A simulation sent to nobody in finance", "A simulation that uses a ridiculous sender so the pass rate looks good",
        "Practice the attack you actually receive, against the people who can cause the loss.")
    add("5.1", "Standard exception log", "h-public-exception-list", "D",
        "Exceptions to the encryption standard are agreed in private chats and nowhere else. Auditors cannot find them. What should exist?",
        "More private chats", "No exceptions ever, even when a system cannot comply", "A rule that chat is the system of record", "A register of exceptions the auditor and the owner can both find",
        "An exception that cannot be found will be treated as a violation, and it cannot be expired.")
    add("5.2", "Risk owner", "h-owner-not-security", "B",
        "Security identifies a risk to payroll. The payroll director says security owns the business impact because security wrote the paper. Who should own the business risk?",
        "The person who typed the risk register", "The payroll director, who owns the process that would stop", "Nobody", "The auditor",
        "Security can identify and advise. The business owner of the process owns the risk to that process.")
    add("5.5", "Management response", "h-response-is-not-agreement-only", "C",
        "Management writes 'we agree' on a finding and describes no action and no date. What is the response missing?",
        "The word agree, which is absent", "A logo", "An action and a date", "A promise to discuss it someday",
        "Agreement is not a plan. The response needs what will change and when.")
    add("5.4", "Cross border support", "h-support-sees-data", "A",
        "A support vendor in another country can open customer records 'to help.' The privacy notice says data stays in-country. What is the contradiction?",
        "Support access is a transfer, whatever the notice says", "Support cannot see data by definition", "Notices override contracts and reality", "In-country means any country the vendor likes",
        "If a person abroad can open the record, the data left. The notice has to match the access.")
    add("5.3", "Termination assistance", "h-transition-help", "D",
        "You leave a vendor and need ninety days of help moving the data, or you cannot leave. The contract is silent. What clause is missing?",
        "A clause that deletes your right to the data", "A clause that raises prices during the move", "Nothing. Silence means they must help forever for free", "Termination assistance: a defined period of help and a data export",
        "Without an exit clause, the vendor can make leaving impossible. That is lock-in as a risk.")
    add("5.6", "Refresh", "h-after-incident-training", "C",
        "A real payment fraud succeeds. The next training cycle is eight months away. What should happen sooner for the people who pay vendors?",
        "Nothing until the annual video", "A punishment email with names", "A short refresher on the exact fraud that just worked, plus a control change", "A new poster in a different building",
        "The incident is the curriculum. Waiting eight months wastes the lesson.")
    add("5.2", "Correlation of risks", "h-same-vendor-two-risks", "A",
        "The risk register lists the identity vendor and the mail vendor as independent. They are the same company. Why does that matter?",
        "The risks are correlated. One outage is both lines of the register", "They are more independent because the products have different names", "Correlation is impossible", "The register should hide the relationship",
        "Independent lines that share a vendor double-count your confidence.")
    add("5.1", "Guideline misuse", "h-guideline-enforced-as-standard", "B",
        "A guideline says a particular passphrase style is recommended. A team is punished for documenting a different approved method. What was misused?",
        "A standard was treated as optional", "A guideline was enforced as if it were a standard", "A procedure was missing screenshots", "A law was repealed",
        "If you punish deviations from a recommendation, you have secretly created a standard.")
    add("5.5", "Conflict of interest", "h-auditor-sells-the-fix", "D",
        "The firm that audits a control also sells the only remediation and finds that you always need more of their product. What independence problem is that?",
        "None. Auditors should sell the fix", "A healthy separation", "A required pairing", "The auditor benefits from the finding",
        "If the auditor's revenue rises with the finding, the finding is not independent.")
    add("5.4", "Retention conflict", "h-security-versus-privacy-retention", "C",
        "Security wants to keep detailed employee location data for five years for investigations. Privacy says the purpose is exhausted after 30 days. How is that resolved?",
        "Security always wins", "Privacy always deletes even legal holds", "By a written decision that names the purpose, the limit, and any legal exception", "By keeping it forever and not writing it down",
        "Competing duties get a decision. The longer preference does not automatically win.")
    add("5.3", "Assessment scope", "h-soc-scope-miss", "A",
        "A SOC report covers the vendor's physical data center and not the cloud product you actually bought. Why is the report the wrong evidence?",
        "The scope is not the service you use", "Physical data centers include every cloud product", "Scope does not matter", "You should ignore scope and read the opinion",
        "An opinion about a different system is not an opinion about your vendor's product.")
    add("5.6", "Measure harm", "h-credential-rate", "B",
        "Leadership celebrates a low click rate. The few people who click are the ones who can change vendor bank accounts, and they also enter passwords. What metric is missing?",
        "Click rate is the only metric that matters", "Whether the people who can move money are the ones failing, and whether credentials are entered", "A higher click rate", "The font of the email",
        "A low average can hide a high rate in the one team that can cause the loss.")
    add("5.1", "Version of policy", "h-which-policy-applied", "A",
        "Two versions of the access policy exist. A manager followed the old one. An incident follows. What governance fact failed?",
        "People could not tell which version was in force", "Policies should not have dates", "Old versions should be the default", "Version control is only for code",
        "A policy system has to make the current version obvious and retire the old one.")
    add("5.2", "Near miss", "h-near-miss-is-data", "D",
        "A bad change almost took payments down and was rolled back. No incident was declared and the near miss was not recorded. What was lost?",
        "Nothing. Near misses are not information", "A reason to punish the person who rolled back", "The rollback, which was a mistake", "A chance to fix the change process before the next one does not roll back",
        "Near misses are risk data. Throwing them away waits for the real outage.")
    add("5.5", "Control design vs operation", "h-designed-not-operated", "C",
        "A procedure exists and matches the standard. For six months nobody performed it. An auditor says the design is fine. What else must they say?",
        "The control is effective", "Design is the same as operation", "The control did not operate", "A procedure that exists cannot fail",
        "Design and operation are different tests. A beautiful procedure nobody runs is not an operating control.")
    add("5.3", "Notification by vendor", "h-vendor-notice-sla", "B",
        "Your contract does not say when a vendor must tell you about a breach of your data. They tell you ninety days later. What clause was missing?",
        "A clause forbidding them from telling you", "A breach-notice deadline", "A clause that ninety days is the legal maximum for every law", "A clause that notice is optional",
        "If the contract is silent, you learn about your own customers when the vendor feels like it.")
    add("5.4", "Lawful basis", "h-basis-not-convenience", "A",
        "A team wants to collect biometric data because it would be convenient for the lobby. They have not identified a lawful basis. What is the status of the project?",
        "It cannot proceed on convenience alone", "Convenience is a lawful basis everywhere", "Biometrics are not personal data", "The lobby is exempt",
        "Biometric collection needs a basis. Convenience is not one.")
    add("5.6", "Manager duty", "h-manager-model", "D",
        "A manager forwards a suspicious wire request to the team with the note 'just pay it, I already replied.' What does awareness training for managers have to include?",
        "That managers are exempt from verification", "That replying makes a fraudulent request legitimate", "That staff should ignore verification if a manager is impatient", "That managers are targets and that urgency from a manager is itself a reason to verify",
        "Attackers impersonate managers because it works. Training has to tell staff that the pressure is the signal.")
    add("5.1", "Control owner", "h-control-owner", "C",
        "A standard requires access reviews. Nobody is named to perform them, and they do not happen. What role is vacant?",
        "The data subject", "The auditor who should perform management's control", "The control owner", "The vendor",
        "A control without an owner is a sentence. The owner is the person who makes it happen.")
    add("5.2", "Treat or tolerate", "h-tolerate-word", "A",
        "A residual risk sits within appetite and is recorded with a review date. Which word describes that state?",
        "Accepted or tolerated", "Avoided", "Transferred to an unnamed party", "Eliminated",
        "Within appetite and recorded is acceptance. It is not elimination.")
    add("5.4", "Vendor privacy", "h-privacy-review-with-security", "B",
        "Security reviews a vendor's firewall and does not ask what personal data they will hold or for how long. Why is the review incomplete?",
        "Firewalls are privacy", "Privacy questions are part of the vendor decision, not a sequel you might skip", "Data type does not matter", "Retention is a security-only metric",
        "A vendor who holds personal data is a privacy decision and a security decision.")
    add("5.5", "Issue rating", "h-material-weakness", "D",
        "A missing control could allow a material error in financial reporting and the auditor says so in those words. Which kind of finding is that, relative to a minor paperwork gap?",
        "A minor deficiency by definition", "An observation with no importance", "A typo", "A material weakness, more serious than a trivial gap",
        "Material means it matters to the conclusion. Not every finding is material, and this one is.")
    add("5.3", "Due diligence depth", "h-high-risk-vendor-deeper", "A",
        "A cafeteria vendor and a vendor who will host customer health records go through the same one-page questionnaire. What is wrong with using one depth?",
        "The health-data vendor needs a deeper assessment than the cafeteria", "The cafeteria needs a penetration test of the kitchen and the health vendor needs nothing", "Depth should be identical for all vendors", "Questionnaires are illegal for health data",
        "Due diligence scales with the data and the dependence. One page is not a health-data review.")
    add("5.6", "Repeat clickers", "h-coach-not-only-shame", "B",
        "The same three people fail every phishing simulation. The only response has been a monthly email shaming them. Clicking continues. What is a better next step?",
        "Louder shaming", "Coaching, a look at whether they are targeted more, and a control that does not depend on them being perfect", "Ignoring them", "Removing the simulations",
        "If the same people fail, the program needs a different intervention and the process needs a backstop.")
    add("5.2", "Risk acceptance expiry", "h-acceptance-expires", "C",
        "A risk was accepted for one year because a compensating control existed. The year is up and the compensating control was removed. What is the state of the acceptance?",
        "Still valid, acceptances are permanent", "Stronger, because the control is gone", "Expired, and the risk has to be re-decided", "Transferred",
        "An acceptance is for a stated condition and time. Change the condition and the decision is over.")
    add("5.1", "Procedure test", "h-procedure-untested", "A",
        "A disable-account procedure has never been followed by anyone except its author. On the day it is needed the screenshots do not match the tool. What should have happened earlier?",
        "Someone other than the author should have executed it", "The procedure should have stayed untested so it felt new", "Screenshots should be trusted forever", "Procedures should be oral",
        "An untested procedure is a story. A second person finds the stale screenshots.")
    add("5.4", "Data map", "h-flow-map", "D",
        "Privacy asks where customer data flows, including vendors and backups. Engineering has network diagrams and no data flows. What diagram is missing?",
        "Another network diagram", "A rack elevation", "A cable color chart", "A data-flow map",
        "Network diagrams show pipes. Privacy needs to know which data moves through them.")
    add("5.5", "Rotation of auditors", "h-familiarity", "B",
        "The same auditor has reviewed the same control for fifteen years and has become close friends with the operator. Samples have gotten smaller. What risk is that?",
        "Too much independence", "Familiarity. The reviewer may stop testing", "A legal requirement to shrink samples", "A material improvement",
        "Familiarity threatens independence. Rotation exists for that reason.")
    add("5.3", "Insurance limit", "h-limit-too-small", "A",
        "A vendor holds data whose loss would cost you far more than the vendor's insurance limit, and the contract caps their liability at that limit. What are you still carrying?",
        "The loss above the cap", "Nothing. A cap transfers the whole loss", "The vendor's entire risk", "No residual risk",
        "A cap is a decision about who keeps the tail of the loss. That tail is still yours.")
    add("5.6", "Physical social", "h-badge-challenge", "C",
        "Awareness training says to challenge unbadged people in the finance hallway. Staff never do it because they feel rude. Which reinforcement matches the training?",
        "A poster that repeats the same sentence", "Punishing people who challenge visitors", "Leadership doing it visibly, and a simple way to call security so staff are not improvising", "Propping the door open so challenging is unnecessary",
        "A behavior that feels rude will not happen unless it is modeled and made easy.")
    add("5.2", "Risk committee", "h-committee-decides", "D",
        "High risks are supposed to be accepted only by a committee. A director accepts one in a side meeting and the committee never sees it. What failed?",
        "The committee's lunch", "A rule that side meetings are the method", "Nothing. Any director is the committee", "The path. The decision was made outside the forum that has the authority",
        "Authority that is bypassed is not authority. The side meeting does not become the committee.")
    add("5.4", "Deletion proof", "h-prove-deletion", "B",
        "A person asks for deletion and you reply 'done' while backups and a vendor still hold the data. What is the incomplete part?",
        "The reply was too polite", "The copies. Deletion includes the places you actually stored it", "The person's request", "The spelling of done",
        "Saying done is not deletion. The vendor and the backups are still processing.")
    add("5.1", "Metrics", "h-metric-can-be-gamed", "A",
        "A team is rewarded for closing audit findings quickly and starts closing them without fixes. What did the metric encourage?",
        "Closure theater. The metric ignored whether the control changed", "Real fixes", "Longer investigations", "Better evidence",
        "People optimize the number you pay them for. If the number is closure, you will get closure.")
    add("5.5", "Combined assurance", "h-do-not-retest-blindly", "C",
        "A competent internal team already tested a control this month with good workpapers. An external auditor can rely on that work or retest. What should drive the choice?",
        "Always retest because other work never counts", "Never look at their workpapers", "The quality and independence of the existing work, not a ritual", "Whichever is faster to invoice",
        "Good work can be relied on. Blind retesting wastes time. Blind trust is also a failure. You look at the work.")
    add("5.3", "Continuous vendor", "h-vendor-monitoring", "D",
        "A vendor was assessed the day the contract was signed and never again. Three years later their controls have changed. What process was missing?",
        "A longer initial questionnaire and nothing else", "A rule that vendors are static", "Ignoring news about the vendor", "Ongoing monitoring, not only onboarding assessment",
        "Vendor risk starts at onboarding and continues. A three-year-old yes is not a current yes.")
    add("5.6", "Local language", "h-training-language", "A",
        "Security training is only in one language. A third of the staff work in another language and click phishing tests at a much higher rate. What is the likely gap?",
        "They were trained in a language they do not work in", "Phishing tests are invalid if someone is bilingual", "Language never affects reporting", "The higher rate proves they are careless rather than untrained",
        "Training that cannot be understood is not training. The click rate is telling you that.")
    add("5.2", "Risk velocity and detect", "h-fast-risk-needs-detection", "B",
        "A risk can materialize in minutes and the only detection is a monthly report. Why are those two facts in conflict?",
        "Monthly reports are real-time", "The harm arrives faster than the detection", "Detection should be slower than the risk", "Minutes-long risks do not need detection",
        "A monthly report cannot respond to a minutes-long event. The detection has to match the velocity.")
    add("5.4", "Privacy by design", "h-build-it-in", "C",
        "A product is about to launch and privacy is asked to 'review the brochure.' Data collection was finished months ago. What was skipped?",
        "Brochure fonts", "A last-minute poster", "Privacy involvement while the collection could still be changed", "A penetration test of the brochure",
        "Privacy by design means the decisions happen while you can still change the collection, not on the brochure.")
    add("5.1", "Speak-up", "h-whistleblower-path", "A",
        "Employees who see a control being bypassed have no path except telling the manager who is bypassing it. What path is missing?",
        "A reporting path that does not end at the person being reported", "A requirement to stay silent", "A public chat named after the manager", "A process that punishes the reporter",
        "If the only door is the person causing the problem, you will not hear about the problem.")
    add("5.5", "Root cause", "h-repeat-finding", "D",
        "The same finding appears in three audits. Each time it is 'fixed' by retraining the person who failed a step. What has nobody examined?",
        "The person's name", "The training vendor's logo", "A new poster", "The process that makes the failure likely",
        "Retraining as the only fix means you think the process is fine. Three repeats say it is not.")
    add("5.6", "Sim safety", "h-sim-no-real-payload", "B",
        "A phishing simulation uses a real malware attachment so the results are 'accurate.' Why is that a bad test?",
        "Simulations should harm the endpoint", "A simulation should measure behavior without compromising the company", "Real malware is required for a valid metric", "Attachments cannot be simulated",
        "You do not infect the company to measure whether people would have been infected.")
    add("5.3", "Right to delete", "h-vendor-backup-deletion", "C",
        "Your contract requires the vendor to delete data at exit, and their backups keep it for seven years with no mention in the contract. Where is the gap?",
        "There is no gap. Backups are imaginary", "The contract already describes the seven years", "The backup retention was not in the deletion promise", "Deletion cannot include copies",
        "If the contract says delete and the backups do not, the contract and the system disagree. That has to be explicit.")
    add("5.2", "Emerging risk", "h-register-update", "A",
        "A new product collects biometrics and is not in the risk register. The register was approved last year and is treated as frozen. What is wrong?",
        "The register is a living document. A new product is a new risk", "Registers must be frozen", "Biometrics are not a risk", "Last year's approval covered every future product",
        "A frozen register describes last year. New processing is a new entry.")
    add("5.4", "Children notice", "h-age-gate", "D",
        "A service collects profiles and does not ask age, in a place where children's data has extra rules. What did the design fail to do?",
        "Assume everyone is an adult", "Collect more data just in case", "Avoid knowing, so the rules cannot apply", "Determine whether children are users and apply the extra limits if they are",
        "Not asking is not a compliance strategy when the service is likely to be used by children.")
    add("5.1", "Board minutes", "h-decision-recorded", "B",
        "The board discusses a major risk and no minutes record the decision. Later nobody agrees what was decided. What failed?",
        "The discussion, which should not have happened", "The record of the decision", "The risk, which should have stayed oral", "A requirement that boards avoid minutes",
        "An unrecorded decision will be remembered differently by each person. Minutes are the control.")
    add("5.5", "Issue trend", "h-trend-not-one-audit", "C",
        "One audit is clean and the previous four found the same control failing. Leadership cites the clean audit. What context is missing?",
        "None. The latest audit erases the others", "Trends do not matter", "The history. One clean sample does not erase a repeating failure", "A rule that only the worst audit counts",
        "A trend of failure is the story. A single clean sample is a chapter.")
    add("5.6", "Local champion", "h-champion-not-a-substitute", "A",
        "Each site has a volunteer 'security champion' and no time or training for the role. Incidents are still blamed on the champion. What is the champion not?",
        "A substitute for a control and a staffed function", "A volunteer", "A person who can help route questions", "Someone who needs time and training if you want the role to be real",
        "A champion can help. They cannot be the unpaid security team you blame.")
    add("5.3", "Assessment findings", "h-vendor-findings-tracked", "D",
        "A vendor assessment finds missing logs and the contract is signed anyway with no tracking of the finding. What should have happened to the finding?",
        "It should have been forgotten so the deal could close", "It should have been hidden from the business owner", "It should have voided every future assessment", "It should have been accepted with an owner and a date, or fixed before go-live",
        "A finding that vanishes at signature is how you buy the risk without saying so.")
    add("5.2", "Risk language", "h-cause-event-impact", "B",
        "Which phrasing is the most useful risk statement?",
        "The firewall is bad", "If the single payment site is down for a day because of a flood, orders stop", "Risk number 12", "Red",
        "A usable statement has a cause, an event, and a business impact. 'Bad' and 'red' do not.")
    add("5.4", "Access review privacy", "h-who-sees-hr-data", "A",
        "Security staff can browse every HR file because their accounts were copied from IT administrators. They need only a feed of starters and leavers. What principle applies?",
        "Need to know. The feed is the need. The whole file is not", "Security should always see all HR data", "HR data is not personal", "Copies of admin rights are least privilege",
        "The purpose is joiner and leaver data. The rest of the file is excess.")
    add("5.6", "After click", "h-coach-content", "C",
        "Someone clicks a simulated phish and the only feedback is 'you failed' with no example of the cue they missed. What would make the simulation teach?",
        "A louder failure banner", "A public ranking", "A short explanation of the cue and what to do next time", "No feedback",
        "Failure without the cue is a score. The cue is the lesson.")
    add("5.1", "Policy conflict", "h-two-policies-conflict", "A",
        "The security policy requires hardware keys for admins. A local operations memo says shared passwords are fine if they are long. Which document should win, and what should happen to the memo?",
        "The policy wins. The memo is brought into line or formally excepted", "The memo wins because it is newer and local", "Both apply and staff choose", "The longer password is a hardware key",
        "Local memos do not overrule policy. Conflict is resolved by changing the memo or recording an exception.")
    add("5.5", "Data analytics audit", "h-full-population", "D",
        "Access-change logs exist for every change. An auditor samples 25 because that is what they did last year, even though they could test every change automatically. What is the missed opportunity?",
        "A smaller sample", "Destroying the logs", "A verbal inquiry", "Testing the whole population when the data allows it",
        "A sample is a compromise. If you can test every change cheaply, the sample is a weaker choice.")
    add("5.3", "Exit drill", "h-untested-exit", "B",
        "The contract says you can export all data within 30 days of notice. Nobody has ever exported it. The vendor's API has changed. What is the status of the 30-day promise?",
        "Proven", "Unproven. The export has never been run against the current API", "Guaranteed by the sentence", "Impossible to test",
        "An exit right you have not exercised is a sentence. The changed API is a hint that it may already be wrong.")
    add("5.4", "Incident record", "h-privacy-incident-log", "C",
        "Small privacy incidents are fixed quietly and never recorded, so the annual report shows zero incidents. What is wrong with the report?",
        "Zero is always suspicious and therefore the report should invent incidents", "Quiet fixes are illegal even when no data was involved", "The report is only true if the log exists. Unrecorded incidents make the zero false", "Annual reports should not mention privacy",
        "If you do not record small incidents, you cannot honestly report zero, and you cannot see the pattern.")
    add("5.6", "Phish button", "h-report-button", "A",
        "Reporting a suspicious message requires forwarding it to a mailbox nobody monitors. A button that reports to the SOC is proposed. Why is the button the better control?",
        "It is one step and it reaches people who respond", "Unmonitored mailboxes are faster", "Buttons are decorative", "Forwarding to nowhere trains good habits",
        "The path has to be easy and it has to arrive. A dead mailbox teaches people not to report.")
    add("5.2", "Treatment status", "h-overdue-treatment", "D",
        "A treatment was due in March. It is November and the status is still 'on track' because nobody updated it. What is the register hiding?",
        "A completed control", "A transferred risk", "An avoided product", "A missed date. 'On track' is false",
        "Status that is not updated is fiction. Overdue has to look overdue.")
    add("5.1", "Training as control", "h-training-is-not-the-only-control", "B",
        "The only control against payment fraud is an annual video. No callback is required. What is the design error?",
        "Videos are technical controls", "Awareness is being used as a substitute for a process control", "Callbacks are awareness", "Annual videos block fraudulent wires",
        "Training helps people notice. The process still has to require a callback the video cannot perform.")
    add("5.5", "Scope change", "h-audit-scope-change", "C",
        "Halfway through an audit the team drops the cloud-admin population because early samples look bad. What integrity problem is that?",
        "None. Bad samples should be dropped", "Scope should follow the results", "Changing scope to avoid a bad result biases the opinion", "Cloud admin is unauditable",
        "You do not delete the population because it is failing. That is how opinions are bent.")
    add("5.3", "Subprocessor list", "h-list-subprocessors", "A",
        "You ask a vendor for the list of companies that can see your data. They refuse and say it is confidential. Why is the refusal a problem?",
        "You cannot assess parties you are not allowed to know about", "Subprocessors are never relevant", "Confidentiality of the list overrides your duty", "The list would be a penetration test",
        "If you cannot know who has the data, you cannot do due diligence on them.")
    add("5.4", "Default privacy", "h-default-settings", "B",
        "A product shares profiles publicly unless the user finds a buried setting. A privacy-by-default approach would do what instead?",
        "Share more, so users can opt out later if they notice", "Start from the less exposing setting and let people opt in to sharing", "Hide the setting entirely", "Share publicly and call it encryption",
        "Default is what most people will have. Privacy by default picks the safer starting point.")
    add("5.6", "Metrics gaming", "h-report-without-click", "D",
        "People forward the simulated phish to the reporting mailbox and also click the link, and the dashboard counts them as a report success. What is the metric hiding?",
        "Nothing. A report erases the click", "The simulation vendor's fee", "That reporting is bad", "The click. A person who reports and still clicks has not shown the behavior you wanted",
        "The dangerous act was the click. A metric that ignores it will be gamed.")
    add("5.2", "Control failure risk", "h-key-control-down", "C",
        "The risk register assumes the identity provider works. Today it is down and every 'mitigated' risk that depended on it is wide open. What did the register understate?",
        "Nothing. Mitigated means gone", "The vendor's stock", "Dependency on a key control. When it fails, residual risk jumps", "ALE, which includes outages automatically",
        "Residual risk is only as good as the control it assumes. A down identity provider reopens the risks.")
    add("5.1", "Speak truth", "h-no-retaliation", "A",
        "An employee reports that a control is being bypassed and is then removed from the project. Others stop reporting. What protection failed?",
        "Non-retaliation. The report path is now closed in practice", "A firewall", "A backup", "A penetration test",
        "If reporting costs someone their project, the next person will not report.")
    add("5.5", "Evidence date", "h-evidence-freshness", "B",
        "An auditor is shown a screenshot from three years ago for a control that must operate weekly. Why is the screenshot weak?",
        "Screenshots cannot exist", "It is outside the period under review", "Old evidence is stronger", "Weekly controls are proven by one old picture",
        "Evidence has to sit inside the period you are claiming. Three years ago is a different era.")
    add("5.4", "Purpose creep", "h-new-model-new-purpose", "D",
        "Data collected to deliver a product is later used to train a model sold to others. The notice never mentioned training. What changed?",
        "Nothing. Data can be reused freely", "The encryption", "The backup schedule", "The purpose. Training is a new use and needs its own basis",
        "A new purpose is a new decision. The original collection does not cover it.")
    add("5.3", "Concentration test", "h-exit-drill-vendor", "A",
        "You have never switched away from your identity vendor even in a test. The board believes you could do it in a week because the contract says so. What is missing?",
        "A tested exit. The contract is not a drill", "A longer contract", "A decision to never test", "A belief, which is evidence",
        "Exit time is measured by a test. A sentence that says one week is a hope.")
    add("5.6", "Local law", "h-training-local-rules", "C",
        "Global training says employees may take customer lists home. One country's rules forbid that. Staff in that country follow the global video. What did the training ignore?",
        "Nothing. Global always wins", "The video's music", "Local obligations that are stricter than the global baseline", "A requirement to teach the looser rule everywhere",
        "A global baseline cannot authorize what a local rule forbids. Training has to say so.")
    add("5.2", "Risk workshop", "h-workshop-invites-operators", "B",
        "A risk workshop includes only security staff. The people who run payments are not there, and the register misses how payments actually fail. Who was missing?",
        "More security staff", "The operators who know the failure modes", "A penetration tester as the only voice", "Nobody. Security can invent the business process",
        "The people who run the process know how it breaks. A workshop without them is a guess.")
    add("5.1", "Policy audience", "h-readable-policy", "A",
        "The access policy is forty pages of legal prose and frontline staff cannot say what it requires of them. What is the practical failure?",
        "The people who must follow it cannot extract the rule", "Policies should be incomprehensible so they feel official", "Length is the control", "Frontline staff are not an audience",
        "A policy that cannot be followed will not be followed. Clarity is part of the control.")
    add("5.5", "Retest independence", "h-retest-by-operator", "D",
        "The person who failed to run a control is asked to gather the evidence that they now run it, and nobody else looks. Why is that a weak retest?",
        "It is the strongest retest", "Operators cannot touch evidence", "Retests are optional", "The person is grading their own correction",
        "Retest needs someone who can say the evidence is real. Self-grading is how the same gap returns.")
    add("5.4", "Incident threshold", "h-small-breach-still-logged", "C",
        "A misdirected email sends one customer's data to the wrong customer and is not logged because 'it was only one.' Why does that reasoning fail?",
        "One record is not personal data", "Logging is optional under one hundred records", "One affected person can still be an incident, and the pattern of 'only one' will never be visible if you do not log it", "Email cannot disclose data",
        "Thresholds may change notice. They do not make a disclosure a non-event, and they do not justify forgetting it.")
    add("5.6", "Positive reporting", "h-thank-the-report", "A",
        "A person reports a real phish and their manager says nothing. The next time they are unsure, they do not report. What reinforcement was missing?",
        "A thank-you or other signal that reporting was the right act", "A public scolding", "Silence, which is the best teacher", "A note that reporting wastes time",
        "Behavior that is ignored fades. Reporting has to be visibly the right move.")
    add("5.3", "Audit right use", "h-use-the-right", "B",
        "The contract allows an audit of a high-risk vendor. Nobody has ever used the right, and the latest incident was at that vendor. What was wasted?",
        "Nothing. Rights are decorative", "The contractual ability to look before the incident, or at least after it", "A requirement to avoid audits", "The vendor's marketing budget",
        "A right you never use does not reduce risk. After an incident it is one of the tools you already paid for.")
    add("5.2", "Appetite statement", "h-appetite-is-specific", "D",
        "The appetite statement says 'we are risk averse' and nothing else. Teams cannot tell whether a one-hour payment outage is acceptable. What is missing?",
        "The word averse, which is too specific", "A longer adjective", "A ban on all risk statements", "A statement concrete enough to decide a real case",
        "Appetite has to decide cases. A slogan does not tell a team whether one hour is allowed.")
    add("5.1", "Procedure owner", "h-procedure-owner", "C",
        "A procedure's screenshots are a year out of date and the tool has changed. The author left. Who should have been keeping it true?",
        "Nobody. Procedures are frozen at birth", "The auditor", "A named owner who reviews it on a cycle", "The vendor of the tool, automatically",
        "Procedures rot when the tool changes. An owner and a review cycle are how they stay true.")
    add("5.5", "Fraud lens", "h-audit-fraud-inquiry", "A",
        "An audit of payments never asks about override, collusion, or who can both create a vendor and pay them. Findings say the reconciliations exist. What lens was missing?",
        "Whether one person or a pair can defeat the control", "A check that the spreadsheet opens", "A count of the rows only", "A ban on talking about fraud",
        "A reconciliation that the same person can override is not the control the paper describes.")
    add("5.4", "Rights portal", "h-access-request-clock", "B",
        "People can email any employee to ask for their data, and those emails are often lost. The clock on the request still runs. What would make the clock survivable?",
        "Telling people not to ask", "One intake path that is monitored and timed", "A longer legal clock obtained by losing the email", "Deleting the request",
        "A right that depends on emailing the right stranger will be missed. One door, with a timer, is the control.")
    add("5.6", "Contractor onboarding", "h-same-day-training", "D",
        "Contractors get production credentials at the gate and a link to training they may never open. Which pairing matches the risk?",
        "Credentials first, rules never", "Training a year later", "No rules for contractors", "Credentials only after the relevant rules are acknowledged, with the same reporting duties as employees",
        "The moment of access is the moment the rules have to be real.")
    add("5.3", "Breach cooperation", "h-vendor-coop", "C",
        "A vendor breach clause says they will tell you 'as appropriate' and they decide what you may say to your customers. Why is that weak?",
        "It is strong because they decide", "Your customers are theirs", "You do not control the notice about your own customers, and the timing is undefined", "Appropriateness is a 72-hour standard",
        "Notice about your customers cannot be a courtesy the vendor defines alone.")
    add("5.2", "Risk scoring games", "h-score-shopping", "A",
        "A team rescores a risk from high to low the day before a launch without a new control, so the launch is allowed. What was gamed?",
        "The score. The risk did not change", "The control, which was added", "The appetite, which was formally revised", "The incident that already happened",
        "Changing the number to fit the launch is not a treatment. The risk is the same as yesterday.")
    add("5.1", "Policy storage", "h-where-policy-lives", "B",
        "The current policy is in someone's inbox. The intranet has a different file. Staff follow a third copy in a team folder. What is the failure?",
        "Too much availability", "No single source of truth", "Policies should be stored in inboxes", "Three copies make it stronger",
        "If people cannot find the current file, they will follow a convenient one.")
    add("5.5", "Action plan", "h-date-slips", "C",
        "Every audit action's date slips by a quarter, every quarter, and the status stays 'on track.' What should the report show?",
        "On track", "A green color", "That the dates keep moving and the actions are not on track", "That slipping dates are a form of completion",
        "A moving date is a miss. Calling it on track hides the miss.")
    add("5.4", "Children's consent", "h-parent-consent", "A",
        "A service aimed at young children collects accounts with only the child's click on 'I agree.' A rule requires a parent. What is the defect?",
        "The child's click is not the consent the rule requires", "Children can always bind a contract", "Parent consent is optional decoration", "The agree button is a hardware key",
        "Where a parent has to consent, the child's click does not meet the rule.")
    add("5.6", "Metrics ownership", "h-who-owns-phish-metric", "D",
        "Phishing failure rates are collected and never discussed with the managers of the teams who fail. The security team is told to 'fix the humans.' What is missing?",
        "More blame sent by email", "A decision that managers have no role", "A longer video", "A management conversation. Behavior in a team is a manager's job, not only a security video",
        "Security can supply the simulation. Managers change the local behavior.")
    add("5.3", "Due diligence file", "h-decision-file", "B",
        "A vendor is approved and the questionnaires, the report, and the decision are not kept. A year later you cannot explain why you approved them. What file is missing?",
        "A marketing brochure", "The due-diligence record of what you reviewed and who accepted the residual risk", "A verbal memory", "A new assessment that pretends the first one was documented",
        "If you cannot show why you approved a vendor, you did not finish the assessment.")
    add("5.2", "Risk and incident", "h-incident-updates-register", "A",
        "A real outage matches a risk that was rated rare. The register is not updated. What should change?",
        "The likelihood. Reality just gave you data", "Nothing. Incidents are not allowed to affect the register", "The risk should be deleted so the incident is not embarrassing", "The appetite, automatically, to whatever happened",
        "An incident is evidence about likelihood. The register is wrong until you use it.")
    add("5.1", "Control self assessment", "h-csa-limits", "C",
        "Teams score their own controls as green every quarter and no one samples the scores. A later audit finds the controls off. What was the self-assessment missing?",
        "More green", "A ban on self-assessment", "Independent sampling. Self-scores without a check will drift to green", "A requirement that teams never look at their controls",
        "Self-assessment can be useful and will be optimistic unless someone tests it.")
    add("5.6", "Scenario drill", "h-finance-drill", "D",
        "Finance has never practiced a fake vendor-bank change. The real one succeeds on a Friday. What preparation was skipped?",
        "A prize-phish video", "A drill for a different department", "A poster", "A rehearsal of the exact call they had to make",
        "The control was a callback nobody had practiced. Under Friday pressure it was skipped.")
    add("5.4", "Records retention schedule", "h-schedule-applied", "A",
        "A retention schedule says chats die at 90 days. The chat system has no setting for that and keeps them indefinitely. What is the gap?",
        "The schedule is not implemented in the system that holds the data", "The schedule is wrong because the system cannot do it", "Indefinite retention implements a 90-day schedule", "Chats are not records",
        "A schedule that the system cannot perform is a wish. The system has to be able to delete.")
    add("5.5", "Fraud brainstorm", "h-how-would-you-steal", "B",
        "An audit starts by asking how a payment could be stolen despite the described controls, then tests those paths. What is that question for?",
        "To embarrass the owner", "To find the override and collusion paths the happy-path description omits", "To replace testing", "To avoid looking at evidence",
        "The happy path is what the owner describes. Fraud lives in the override.")
    add("5.3", "Security contact", "h-vendor-contact", "C",
        "A vendor incident happens at 2 a.m. and the only contact in the contract is a generic info@ mailbox that is unread overnight. What was missing?",
        "A marketing contact", "A fax number", "A named, tested security contact who answers", "A rule that incidents wait for business hours",
        "A mailbox that nobody reads is not a contact. You find that out at 2 a.m. unless you tested it.")
    add("5.2", "Risk statement test", "h-statement-testable", "A",
        "Which risk statement can be tested six months later?",
        "If the identity provider is down more than one hour, payroll cannot run. We will know because payroll either ran or did not", "The system might have issues", "Security should be better", "Red",
        "A testable statement names an event you can observe. 'Issues' and 'better' cannot be checked.")
    add("5.6", "Champion time", "h-champion-funded", "D",
        "Champions are told to improve security locally and given no hours to do it. They do nothing. What does that result show?",
        "That champions are a bad idea in principle", "That local help is impossible", "That volunteers do not need time", "That an unfunded role will not happen",
        "A role without time is a title. The empty result is the evidence.")
    add("5.1", "Escalation", "h-escalate-risk", "B",
        "A team cannot mitigate a risk that exceeds appetite and does not tell the committee that has authority to accept it. They launch anyway. What path was skipped?",
        "A secret launch", "Escalation to the people allowed to accept that level of risk", "A requirement to hide over-appetite risks", "A path that ends in the same team",
        "If it exceeds what the team can accept, it has to move up. Launching is not escalation.")
    add("5.4", "Vendor list privacy", "h-public-subprocessors", "C",
        "Your notice says you will name the categories of recipients. A major new analytics vendor is added and the notice stays stale. What must move with the vendor?",
        "Nothing", "Only the security questionnaire", "The notice and the record of processing", "The vendor's stock ticker",
        "If you promised to say who receives data, a new recipient updates the notice and the inventory.")
    add("5.5", "Sampling bias", "h-sample-easy-items", "A",
        "An auditor samples the access reviews that were easy to find and skips the ones the owner could not produce. The conclusion is that reviews exist. What bias is that?",
        "Sampling the available items and ignoring the missing ones, which are the likely failures", "A census", "A conservative approach", "A technical impossibility",
        "The reviews you cannot find are the finding. Sampling the tidy pile misses them.")
    add("5.3", "Penetration of vendor", "h-shared-responsibility-test", "D",
        "You are allowed to test your own tenant configuration but not the vendor's underlying platform. A finding is in the platform. Who can fix it, and what is your leverage?",
        "You patch their platform", "Nobody", "The contract is irrelevant", "The vendor fixes the platform. Your leverage is the contract, the report, and the decision to leave",
        "You cannot patch what you do not run. The contract is how you require them to move.")
    add("5.2", "Appetite breach report", "h-report-breach-of-appetite", "B",
        "A measured risk sits outside appetite for a quarter and is not mentioned to the board. The register shows it. What reporting failed?",
        "None. Appetite is optional", "The board was not told about a breach of the limit they set", "The register should have been hidden", "Appetite breaches are good news and can wait a year",
        "Appetite is the board's limit. A breach of it is exactly what they asked to see.")
    add("5.6", "Feedback loop", "h-sim-to-control", "A",
        "Simulations show finance staff approve urgent vendor changes without a callback. Training is updated and the callback script is not. What should have changed besides the video?",
        "The payment process, so the callback is forced", "Only the video's introduction", "The attackers' behavior", "Nothing. Training is the whole control",
        "If the process allows the urgent click, training is asking people to be braver than the process.")
    add("5.1", "Retired policy", "h-archive-old", "C",
        "A retired policy stays on the intranet marked current. A new hire follows it. What publication control failed?",
        "Retirement means leaving the old file in place and labeled current", "New hires should search harder", "The current label and the location of the retired file", "Policies cannot be retired",
        "Retired documents that look current will be followed. Take them out of the current path.")
    add("5.4", "Subject complaint", "h-complaint-path", "D",
        "People have no way to complain about a privacy decision except suing. A rule expects an internal path. What is missing?",
        "A longer notice", "A lawsuit as the only designed path", "A ban on complaints", "An internal complaint path with a response time",
        "A complaint path is how issues get fixed before they become enforcement. Designing only for lawsuits is a gap.")
    add("5.5", "Root cause trend", "h-systemic", "B",
        "Six findings in different systems all trace to 'no owner on exceptions.' What kind of issue is that?",
        "Six unrelated typos", "A systemic issue in how exceptions are owned", "A reason to close all six as duplicates of nothing", "A training problem for one operator",
        "When the same cause shows up in six places, the cause is the system, not the six tickets.")
    add("5.3", "Notice to customers", "h-you-decide-notice", "A",
        "A vendor breach affects your customers. The vendor asks you not to tell them so their brand is protected. Your duty to your customers says otherwise. What governs your notice?",
        "Your duty and your counsel, not the vendor's brand preference", "The vendor's brand", "A rule that vendors control your customer relationships", "Silence",
        "Their brand is their problem. Your customers are your duty.")
    add("5.2", "Control self rating", "h-residual-without-test", "C",
        "A residual risk is marked low because a control is 'in place.' The control has never been tested. What is the rating built on?",
        "Evidence", "A test", "An assertion", "A SOC report",
        "Untested 'in place' is a claim. Residual risk built on a claim is a claim.")
    add("5.6", "Story", "h-story-beats-slogan", "D",
        "Training that uses last quarter's real fraud, with names removed, changes callback behavior. A slogan campaign did not. Why did the story work better?",
        "Slogans are more specific", "People ignore concrete cases", "The story was longer and therefore worse", "It showed the actual decision they will face",
        "People remember the decision they might have to make. They do not remember a slogan.")
    add("5.1", "Exception review", "h-exceptions-reviewed", "A",
        "Exceptions are recorded and never reviewed. Some are five years old and the systems they protected are gone. What process is missing?",
        "A review that expires or renews each exception", "A rule that exceptions are permanent", "Deletion of the register", "A new exception for every user",
        "An exception register without a review is a museum. The old ones should have died.")
    add("5.4", "Inventory owner", "h-inventory-owner", "B",
        "The privacy inventory has no owner. New projects do not update it. Who has to own the inventory for it to stay true?",
        "Nobody. Inventories update themselves", "A named owner with a duty for new processing to register", "The auditor alone", "Each vendor, with no internal owner",
        "An inventory without an owner and a registration duty becomes a stale spreadsheet.")
    add("5.5", "Action evidence", "h-evidence-of-action", "C",
        "An action plan says 'trained the team' and the evidence is a calendar invite. Half the team did not attend. What evidence would close it?",
        "The invite", "A statement that training happened", "Attendance of the people who perform the control, plus the content", "A reschedule",
        "An invite is an intention. Closure needs the people and the content.")
    add("5.3", "Tier vendors", "h-tiering", "D",
        "You spend the same assessment effort on a cafeteria and on the company that hosts your identity provider. What should change?",
        "Nothing. Fairness requires identical depth", "Drop the identity provider review", "Assess only the cafeteria", "Tier the vendors. Identity hosting gets a deeper review than the cafeteria",
        "Effort follows data and dependence. Identical questionnaires are not fairness. They are a miss.")
    add("5.2", "Early warning", "h-leading-indicator", "A",
        "Unowned critical findings older than 30 days are rising, and no incident has occurred yet. How should that number be used?",
        "As a leading indicator that the patch program is slipping, before the incident", "As proof you are safe because there is no incident", "As a reason to stop measuring", "As a penetration-test result",
        "Leading indicators move first. Waiting for the incident wastes them.")
    add("5.6", "Verify channel", "h-known-number", "B",
        "Training says to verify payment changes by calling the number in the email that requested the change. Why does that fail?",
        "It is the strongest check", "The attacker controls that number. Verification has to use a number you already had", "Emails cannot contain numbers", "Callbacks are illegal",
        "Calling the number in the fraudulent mail confirms the fraud with the fraudster.")
    add("5.4", "Retention start", "h-clock-start-retention", "C",
        "A 90-day retention period is counted from the backup date rather than from the collection date, so data lives far longer than 90 days from collection. What is wrong?",
        "Retention should start at backup so it lasts longer", "Clocks are optional", "The clock starts at collection or the event the rule names, not at a later copy", "Backups reset legal clocks by themselves",
        "Copying data does not restart the duty. The rule names the start.")
    add("5.1", "Sanction", "h-policy-has-teeth", "A",
        "A policy forbids a behavior and says nothing about what happens if someone does it. Repeat violations follow. What is missing?",
        "A consequence people believe will be applied", "A longer prohibition", "A second copy of the prohibition", "A slogan",
        "A rule with no consequence is advice. Repeated violations are the evidence.")
    add("5.5", "Population", "h-define-population", "D",
        "An access-review audit defines the population as 'reviews we were given' rather than 'reviews that should exist for every privileged role.' What can the opinion not say?",
        "Anything about the reviews they were handed", "That some reviews were well done", "That the sample of handed-over reviews looked fine", "That privileged roles were reviewed. The population excluded the ones nobody handed over",
        "If the population is 'what we were shown,' the opinion is about what you were shown.")
    add("5.3", "Data location clause", "h-region-clause", "C",
        "The contract allows the vendor to move data to any country. Your regulation does not. What clause has to change before you send data?",
        "The logo clause", "The uptime credit", "The location clause, so data stays where the regulation allows", "The invoice color",
        "A vendor right to move data anywhere will break a residency rule. Fix the clause first.")
    add("5.2", "Treatment evidence", "h-mitigation-evidence", "B",
        "A risk is marked mitigated. The supposed control was never turned on. What should the status be?",
        "Mitigated, because it was typed", "Not mitigated. The control is not operating", "Transferred", "Avoided",
        "Mitigated means the control is real. A plan to have a control is not yet mitigation.")
    add("5.6", "Executive simulation", "h-exec-sim-real", "A",
        "Executives are tested with obvious phish, while the real attacks on them are subtle payment requests from a known partner. The executives 'pass.' What is the test worth?",
        "Little, until it resembles the payment request they actually receive", "Proof they will catch the real attack", "More than a realistic test", "A reason to exempt them",
        "A pass on an easy test is not a pass on the hard one they will see.")
    add("5.4", "Shared mailbox privacy", "h-shared-mailbox-personal", "D",
        "A shared mailbox receives personal data and twenty people read it, including contractors who do not need it. What should limit the readers?",
        "Nothing. Shared means everyone", "A longer password taped nearby", "The contractors' preference", "Need to know. The mailbox is a distribution list for personal data",
        "A shared mailbox is a set of people. That set has to be the set that needs the data.")
    add("5.1", "Control failure escalation", "h-failed-control-up", "C",
        "A key control fails on Saturday and the team plans to mention it at next month's committee if anyone remembers. Appetite says this failure is board-level. What should happen Saturday?",
        "Wait a month", "Fix it quietly with no record", "Escalate now through the path written for that severity", "Post it on a public blog first",
        "Severity paths exist for Saturday. Next month's committee is not the path.")
    add("5.5", "Documented deviation", "h-deviation-log", "A",
        "Operators deviate from a procedure during an incident and the deviation is invisible afterward. A later review cannot tell whether the procedure works. What record is missing?",
        "A record of the deviation and why", "A rule that deviations are forbidden even to save the service", "A deleted procedure", "A blame entry with no facts",
        "Deviations are how you learn the procedure is wrong or the incident was abnormal. Invisible deviations teach nothing.")
    add("5.3", "Continuous evidence", "h-bridge-letter", "B",
        "A SOC report ends in October and you are buying in March. The vendor offers a letter from management about the months in between. What is that letter, relative to the report?",
        "A new Type 2 report", "A bridge. It is management's assertion, weaker than the independent report, and it covers a gap", "Useless by definition and also identical to a Type 2", "A penetration test",
        "A bridge letter covers the gap and is not the same as an independent test of those months.")
    add("5.2", "Risk workshop output", "h-workshop-becomes-register", "D",
        "A workshop produces sticky notes that are photographed and never entered into the register. A year later the notes are gone. What should have happened the same week?",
        "The photo should have been the system of record with no owner", "The notes should have been destroyed sooner", "A second workshop with new notes", "Each real risk should have entered the register with an owner",
        "Sticky notes are not a register. The transfer has to happen while people remember what they meant.")
    add("5.6", "Language of urgency", "h-urgency-is-the-tell", "C",
        "Training says 'slow down when a message forbids you to call and demands a payment today.' A real message does exactly that and a trained clerk calls anyway. What did the training successfully create?",
        "Nothing. The clerk failed and the training is irrelevant", "A guarantee", "A cue that worked when the clerk used it", "A reason to stop training",
        "The clerk did the trained behavior. That is the program working, not a failure of the cue.")
    add("5.4", "Minimization vendor", "h-vendor-data-min", "A",
        "A vendor's integration asks for every HR field when it needs only a name and a work email. Your team is about to send the full extract because the connector allows it. What should you send?",
        "The name and the work email, unless a documented purpose requires more", "Every field, because the connector has the option", "The national IDs, because they are in the file", "A production dump",
        "The connector's ability is not a purpose. Send what the purpose needs.")
    add("5.1", "Sanction consistent", "h-uneven-sanction", "B",
        "A junior employee is disciplined for a policy breach and a senior employee is not, for the same breach. Reporting from juniors continues and reporting about seniors stops. What did the unevenness teach?",
        "That the policy is fair", "That the rule depends on who you are, so some reports are unsafe", "That seniors are exempt in the policy text", "Nothing",
        "Uneven consequences rewrite the policy in practice. People notice.")
    add("5.5", "Population completeness", "h-privileged-list", "C",
        "The list of privileged users used for an access review is built by asking managers who they remember. A known domain admin is missing from the list. What is the population?",
        "Complete, because managers were asked", "Too large", "Incomplete. Memory is not the system of record for privilege", "Proof the domain admin does not exist",
        "Privileged access should come from the systems that grant it, not from memory.")
    add("5.2", "Risk acceptance communication", "h-tell-the-owner", "A",
        "Security accepts a risk on behalf of payroll without telling payroll. Payroll discovers it during an outage. What was skipped?",
        "Telling the business owner who actually carries the outage", "A technical scan", "A penetration test", "A requirement that security silently accept business risk",
        "You cannot accept someone else's outage in secret. The owner has to be in the decision.")
    add("5.3", "Assessment reuse internally", "h-one-assessment-many-buys", "D",
        "Five teams buy the same vendor. Each starts a new questionnaire. The vendor sends five different answers. What would reduce that chaos?",
        "Five more questionnaires", "Letting each team pick their favorite answer", "Hiding previous assessments", "One current assessment the company reuses, with a named owner",
        "The vendor is one risk. Five truths means you do not have an assessment.")
    add("5.6", "Near miss story", "h-tell-the-near-miss", "B",
        "A clerk almost pays a fake vendor and stops because of the callback. The story is not shared. What teaching moment was lost?",
        "None. Near misses should be hidden", "A concrete example of the callback working", "A reason to remove the callback", "A reason to name and shame the clerk",
        "The near miss is the best training you will get, and it is free.")
    add("5.4", "Accuracy source", "h-source-of-truth-person", "C",
        "Two systems have different addresses for the same person and both are used for legal notices. Which privacy problem is that?",
        "Too much encryption", "A successful accuracy program", "No single accurate record, so notices may go to the wrong place", "A retention success",
        "Accuracy means the address you use is the right one. Two addresses means one of the notices is a guess.")
    add("5.1", "Management review", "h-review-inputs", "D",
        "A management review of the security program has no inputs except a slogan. What inputs would make it a review?",
        "A new slogan", "A vendor lunch", "The attendance sheet", "Incidents, exceptions, overdue risks, audit findings, and the decisions requested",
        "A review without inputs is a meeting. The inputs are what make it able to decide.")
    add("5.5", "Repeat sample", "h-resample", "A",
        "An auditor repeats last year's sample of the same 25 accounts because the spreadsheet is handy. Those accounts are known to be clean. What is the sampling problem?",
        "The sample is biased toward what is easy and known-clean", "Repeating a sample is a census", "Handy spreadsheets are random", "Clean accounts prove the dirty ones",
        "A sample of the accounts you already know are clean is not a sample of the population.")
    add("5.2", "Risk committee minutes", "h-committee-minutes", "B",
        "The risk committee meets and decides to accept a high risk. No minutes are kept. Next quarter the decision is described three different ways. What would have prevented the disagreement?",
        "A longer meeting", "Minutes that state the decision, the risk, and the review date", "No record, so everyone is right", "A new committee",
        "The decision is what you can read later. Memory is not a register.")
    add("5.3", "Security addendum", "h-addendum-signed", "C",
        "The security addendum is still in draft on the day data starts flowing. The sales order is signed. What is the control state?",
        "The addendum is in force because it was drafted", "Data cannot flow, so this cannot happen", "The obligations are not in force and the data is already there", "Drafts bind the vendor",
        "A draft is not a contract. Data that moved anyway moved without the security terms.")
    add("5.6", "Callback script", "h-script-on-the-desk", "A",
        "The callback rule exists in a policy nobody in payroll has on their desk. The script they do have says 'process urgent requests quickly.' What will they follow?",
        "The script on the desk", "The policy they have not seen", "Both, somehow", "The attacker's preference",
        "People follow the instruction in front of them. The policy that is not there is not the procedure.")
    add("5.4", "Legal hold vs erasure", "h-hold-beats-erasure", "D",
        "A person asks for erasure of records that are under a legal hold for a dispute about those same records. What happens?",
        "Erasure wins automatically", "The hold is illegal once someone asks", "Both are deleted and the dispute is harder", "The hold wins for those records until it is lifted, and you tell the person why",
        "A real hold on those records is an exception to erasure. You still have to say so.")
    add("5.1", "Owner of exception", "h-exception-owner-leaves", "B",
        "The only owner of a security exception leaves the company. The exception remains in force with no new owner. What is the state?",
        "Healthy", "Unowned. It should be reassigned or closed", "Stronger", "Transferred to the attacker",
        "An exception whose owner left is nobody's job. Reassign it or end it.")
    add("5.5", "Timely", "h-late-audit", "C",
        "A high-risk process is audited every five years because the plan is full. The process changes every quarter. What is the coverage problem?",
        "Five years is continuous", "Quarterly change does not matter", "The audit cycle is slower than the change, so the opinion is about an old process", "Plans cannot be reprioritized",
        "You audit a moving process often enough to see it, or you admit you are looking at history.")
    add("5.6", "Measure the channel", "h-dead-mailbox-metric", "A",
        "The report mailbox receives messages and an auto-reply says they will be read within 30 days. People stop using it. What metric would have shown the failure earlier?",
        "Time to a human response, not the existence of the mailbox", "The number of auto-replies, counted as responses", "The font of the auto-reply", "How full the mailbox can get",
        "A mailbox that answers in 30 days teaches people it is useless. Measure the response.")
    add("5.3", "Right to terminate", "h-terminate-for-breach", "D",
        "A vendor suffers a major breach of your data and the contract has no right to terminate for that event. You want to leave. What is weak?",
        "Your desire to leave", "The breach", "The data", "The contract. A material security failure should be a termination right",
        "If you cannot leave after they lose your data, the contract trapped you with the risk.")
    add("5.2", "Control testing link", "h-register-links-test", "A",
        "The register says a control mitigates a risk. The control test failed last week. The register still says the risk is green. What link is broken?",
        "The register is not fed by the control test", "Green means failed", "Tests should not affect risk", "The risk ceased to exist",
        "A failed control changes residual risk. A register that ignores the test is a picture of a wish.")
    add("5.4", "Notice to subjects", "h-plain-language", "B",
        "A privacy notice is accurate and written so that a normal customer cannot tell what you do with their data. Which quality failed?",
        "Accuracy", "Clarity. A notice people cannot understand does not inform them", "Length, because short is always worse", "Encryption of the notice",
        "A notice is a communication. Accuracy that nobody can read does not do the job.")
    add("5.1", "Sanction communication", "h-people-know-the-rule", "C",
        "People are punished for a rule that was never published to them. What will the punishment not create?",
        "Fear", "Resentment", "A fair expectation that they could have complied", "A story",
        "You cannot expect compliance with a secret rule. Publish it first.")
    add("5.6", "Role of leadership", "h-leader-clicks", "D",
        "A senior leader clicks every simulation and jokes about it. Their team clicks at the same rate. What is the team copying?",
        "The security policy", "A careful callback habit", "Nothing. Teams ignore leaders", "The leader's behavior",
        "People copy the leader, not the poster behind the leader.")
    add("5.5", "Issue owner", "h-audit-issue-owner", "A",
        "An audit issue is assigned to 'the company' and remains open for a year. What assignment would make it movable?",
        "One named owner who can actually change the control", "The company", "The auditor", "A distribution list with no duty",
        "Issues move when a person owns them. 'The company' cannot attend a meeting.")
    add("5.3", "Data minimization contract", "h-contract-fields", "B",
        "A contract allows a vendor to collect 'any data they want' in order to provide a narrow service. Why is that clause a privacy problem?",
        "It minimizes data", "It does not limit collection to the service", "Vendors should decide purposes", "Narrow services need unlimited data by definition",
        "The service is the purpose. 'Any data' is the opposite of a limit.")
    add("5.2", "Overdue review", "h-risk-review-date", "C",
        "Every accepted risk has a review date and none of the dates are watched. A review date passed eight months ago. What process is broken?",
        "Acceptance itself", "The original risk analysis", "The watching of review dates", "The concept of dates",
        "A review date nobody watches is a decoration. The eight months are the evidence.")
    add("5.4", "Children marketing", "h-no-market-to-children", "A",
        "A service knows a user is a child and still uses their data to target ads the rule forbids. The privacy notice is silent. What failed?",
        "The specific limit on using children's data for that targeting", "Advertising in general, which is always forbidden", "The child's ability to consent to anything", "Encryption",
        "Knowing the user is a child is the moment the extra limit applies. Silence in the notice does not lift it.")
    add("5.6", "Drill after change", "h-rehearse-after-change", "D",
        "The payment process changed in January. The last fraud drill was the previous July and used the old process. What is stale?",
        "Nothing. Drills are permanent", "The new process, which should be ignored", "July, which is not a real month", "The drill. People have not practiced the process they actually run",
        "A drill of a retired process trains the wrong habit.")
    add("5.1", "Resource the control", "h-unfunded-control", "B",
        "A policy requires 24-hour review of privileged access alerts. Nobody is staffed on weekends. Alerts sit. What did the policy not come with?",
        "A printer", "The staffing the control requires", "A slogan", "A shorter weekend",
        "A control that needs a person needs the person. A sentence does not staff a weekend.")
    add("5.5", "Follow the data", "h-audit-follows-data", "C",
        "An audit of customer data looks at the main database and not the extracts sent to analysts every Friday. The extracts are where a later breach occurs. What did the scope miss?",
        "The main database", "A need to ignore extracts", "The copies. The data left the system that was audited", "A requirement that extracts are not data",
        "Audit the data, not only the system you like. Extracts are the data.")
    add("5.3", "Insurance evidence", "h-cert-of-insurance", "A",
        "You receive a certificate of insurance and file it as the entire third-party review. What did you not learn?",
        "How they protect data, what they must tell you, and whether you can assess them", "That they have a policy number", "The insurer's logo", "That a certificate exists",
        "A certificate says a policy existed on a date. It is not a control assessment.")
    add("5.2", "Scenario owners", "h-scenario-owner", "D",
        "A disaster scenario is written and no one is named to make the first decision if it happens. The document is admired. What is missing?",
        "Admiration", "A longer scenario", "A second scenario", "A person who is on the hook for the first decision",
        "A scenario without a decision-maker is a story. The first hour needs a name.")
    add("5.4", "Stop processing", "h-stop-on-request", "B",
        "A person objects to a use of their data that is not required for the contract, and the marketing use continues because the batch job was not updated. What was the failure?",
        "The objection was invalid because a batch job exists", "The objection did not reach the processing that had to stop", "Batch jobs are exempt from objections", "Marketing is always required for the contract",
        "An objection that does not stop the job is a record of an objection, not compliance with it.")
    add("5.6", "New hire manager", "h-manager-explains-local", "C",
        "New hires watch a global video and then join a team whose real practice contradicts it. The manager says 'we do it this way here.' What training actually stuck?",
        "The video", "Both equally", "The local practice the manager enforces", "Neither",
        "The local rule wins because it is enforced. The video cannot compete with the manager.")
    add("5.1", "Merge policies", "h-overlapping-policies", "A",
        "Three policies cover access reviews and disagree on the frequency. Teams follow none of them. What cleanup is required?",
        "One current requirement for the frequency, and retirement of the conflicting text", "A fourth policy", "Leaving all three so teams can choose", "Deleting the topic",
        "Conflicting frequencies are no frequency. One rule has to remain.")
    add("5.5", "Issue aging", "h-aging-report", "B",
        "Open audit issues are not aged. Everything looks equally new. Why does leadership misread the program?",
        "They see the age clearly", "A year-old issue looks like yesterday's", "Aging is a penetration test", "New issues are the only ones that matter and the report is right to hide age",
        "Age is the signal of neglect. A report without it hides neglect.")
    add("5.3", "Test the contact", "h-call-the-contact", "C",
        "The contract names a 24-hour security phone number. You have never called it. During an incident the number is a fax tone. What test was skipped?",
        "A test of the fax quality", "A penetration test of the phone company", "A test that the contact path actually answers", "A test of your own marketing number",
        "A contact you have not tried is a number, not a path.")
    add("5.2", "Risk bowtie", "h-causes-and-impacts", "A",
        "A workshop lists only one cause for a payment outage and stops. Operators know of four other causes. What did the single cause cost you?",
        "The other paths that lead to the same harm", "Nothing. One cause is complete", "The impact, which changes with each cause automatically", "A quantitative ALE for all five",
        "If you only treat one cause, the other four still stop payments.")
    add("5.6", "Report the real one", "h-real-phish-after-sim", "D",
        "People report simulations and do not report a real phish that looks different. The simulations all use the same template. What should change?",
        "Stop reporting simulations", "Use only one template forever", "Punish people who report real mail", "Vary the simulations so they match the range of real messages",
        "People learned the template, not the skill. The real message was outside the template.")
    add("5.4", "Data subject verify", "h-verify-the-requester", "B",
        "Someone emails asking for a copy of another person's data and you are about to send it because they knew the name. What must you do first?",
        "Send it", "Verify the requester is the person, or their authorized agent", "Publish it", "Ask the attacker to confirm",
        "An access request from the wrong person is a breach. Identity of the requester is the control.")
    add("5.1", "Resource conflict", "h-say-no", "C",
        "A policy requires a control the budget explicitly removed. Teams are told to comply anyway. What conversation is missing?",
        "None. Unfunded mandates are fine", "A conversation that pretends the budget is unrelated", "A decision to fund the control or change the policy. You cannot honestly require both", "A third document that repeats the policy",
        "An unfunded requirement will be violated. The honest act is to fund it or change it.")
    add("5.5", "Whistleblower audit", "h-audit-the-tip", "A",
        "A credible tip says a control is bypassed every Friday. The audit plan does not include Fridays. What should change?",
        "The sample should include Friday", "The tip should be ignored as inconvenient", "The plan should avoid the day the bypass happens", "Tips are not audit evidence and cannot affect scope",
        "A credible tip is a map. Sampling around it is how you miss the finding.")
    add("5.3", "Shared assessment", "h-stale-shared-assessment", "B",
        "You rely on another customer's assessment of a vendor, done for a different service two years ago. What makes that weak for your decision?",
        "Nothing. Any assessment of the vendor covers every service forever", "The service and the date do not match what you are buying now", "Other customers are always wrong", "Two years is the freshest a report can be",
        "Scope and time have to match. A different service two years ago is a different question.")
    add("5.2", "Risk treatment owner", "h-treatment-owner-capacity", "D",
        "A treatment is assigned to a person who already owns forty overdue treatments. The new one goes overdue too. What did the assignment ignore?",
        "Nothing. Any name will do", "The person's willingness to be blamed", "A rule that owners must be overloaded", "Whether the owner can actually do the work",
        "An owner without capacity is a name on a slide. The treatment will not happen.")
    add("5.6", "Local examples", "h-local-incident-examples", "C",
        "Training uses fictional companies and never mentions the fraud that hit your own finance team. Staff say it does not apply to them. What would make it apply?",
        "More fiction", "A different fictional country", "Use of your own incidents, with names removed", "A ban on examples",
        "People discount stories about someone else. Their own incident is harder to dismiss.")
    add("5.4", "Retention of requests", "h-keep-the-request-record", "A",
        "You delete the record of how you handled an access request, and a regulator later asks how long you took. What can you show?",
        "Nothing reliable. The handling record was the evidence", "The deleted record, restored from imagination", "That you were fast, because you say so", "The requester's private diary",
        "The handling record is how you prove the clock. Deleting it deletes the proof.")
    add("5.1", "Speak-up test", "h-test-the-hotline", "B",
        "A speak-up line is published and has received no calls in three years. Leadership says that proves there are no issues. What else could it prove?",
        "That the line works", "That people do not believe the line is safe or useful", "That three years of silence is always health", "That no test is needed",
        "Silence on a reporting line is ambiguous. It may mean fear or a dead line, not health. Test it.")
    add("5.5", "Root cause category", "h-categorize-causes", "C",
        "Findings are categorized only as 'human error.' Deeper review shows the procedure cannot be followed in the time allowed. What does the category hide?",
        "Nothing. Human error is always the bottom", "The person's name, which is the only cause", "A process cause wearing a human-error label", "A technical CVE",
        "Human error is often the last inch of a bad process. The category stopped the analysis early.")
    add("5.3", "Termination certificate", "h-certificate-of-deletion", "D",
        "You want more than an email saying data was deleted. Which artifact is stronger?",
        "A chat emoji", "A verbal assurance", "A marketing email", "A signed destruction or return certificate tied to the data set",
        "A certificate tied to the data set is evidence. A casual email is a mood.")
    add("5.2", "Risk interdependency", "h-map-dependencies", "A",
        "The register treats 'identity down' and 'payroll down' as unrelated. Payroll cannot log in without identity. What map is missing?",
        "A dependency between the risks", "A rule that risks are never related", "A larger heat map with the same omission", "A decision to score them both green",
        "If one risk causes the other, they are not two independent lines.")
    add("5.6", "Time to report", "h-report-speed", "B",
        "People eventually report phish, on average three days later, after the credential theft. What would you rather measure and shorten?",
        "The length of the training video", "The time from receipt to report", "The number of posters", "How long the phish has already worked",
        "A report that arrives after the theft is a lesson, not a save. Speed is the metric.")
    add("5.4", "Purpose record", "h-purpose-written", "C",
        "A system has been collecting a field for years and nobody can say why. A minimization review asks the question. What is the right default if nobody can name the purpose?",
        "Keep it, because it is old", "Invent a purpose", "Stop collecting it and delete what you cannot justify", "Copy it to more systems so a purpose appears",
        "No purpose means no basis to keep collecting. Age is not a purpose.")
    add("5.1", "Board skill", "h-board-can-read-risk", "A",
        "Board materials use unexplained internal scores and no one on the board can tell whether a score of 40 is bad. What should change?",
        "The scale should be translated into decisions and impact", "The score should be more obscure", "The board should ignore security", "Scores should be removed and not replaced",
        "A score the audience cannot interpret is not communication.")
    add("5.5", "Closure quality", "h-close-with-evidence", "D",
        "Issues are closed when an owner types 'done.' A sample of closures shows no evidence. What should closure require?",
        "The word done", "A deadline that passed", "An email with no attachment", "Evidence a reviewer can re-perform or inspect",
        "Done is a claim. Closure is evidence.")
    add("5.3", "Recycled vendor", "h-reapprove", "B",
        "A vendor was rejected two years ago for weak security and is now being bought by a different team under a new product name. What should the new team not do?",
        "Read the old assessment", "Start from zero and ignore the rejection", "Ask what changed", "Treat the old finding as relevant until shown otherwise",
        "A new logo is not a new control environment. The old rejection is the starting point.")
    add("5.6", "Champion network", "h-champion-route", "C",
        "Champions collect questions and have no route into the security team, so questions die locally. What connection is missing?",
        "A rule that champions must not ask questions", "A poster", "A route and a response time into the security team", "A ban on local questions",
        "A champion without a route is a suggestion box with no back. The route is the control.")
    add("5.2", "Treatment slippage", "h-escalate-slip", "A",
        "A treatment slips twice and the owner does not escalate. The risk remains outside appetite. What should the second slip trigger?",
        "Escalation to the forum that can add resources or formally accept the delay", "Another silent slip", "Deletion of the risk", "A new score that hides it",
        "Repeated slips on an out-of-appetite risk are the escalation condition.")
    add("5.4", "Accuracy after merge", "h-merge-records", "C",
        "Two customer records are merged incorrectly and the wrong person receives the other's data. What has to happen besides fixing the merge?",
        "Nothing. Merges are not disclosures", "A celebration", "Treat the wrong-person disclosure as an incident and fix the merge process", "Delete both people",
        "Sending the wrong person their data is a disclosure. The merge bug is the cause.")
    add("5.1", "Living procedure", "h-procedure-after-tool-change", "B",
        "The identity tool is replaced and the disable-account procedure still shows the old tool. The first real disable takes an hour of guessing. What update was part of the tool change?",
        "None. Procedures update themselves", "The procedure, before the old screenshots strand someone", "A decision to keep the old tool in the document forever", "A ban on procedures",
        "A tool change that does not change the procedure creates an hour of guessing on the worst day.")
    add("5.5", "Positive assurance", "h-state-what-you-did-not-test", "A",
        "An opinion says controls are effective and does not mention that cloud administration was out of scope. A reader would assume it was tested. What should the opinion state?",
        "What was out of scope, so the reader does not invent coverage", "That everything was tested", "Nothing about scope", "That out-of-scope means passed",
        "Silence about scope is how readers assume coverage you did not do.")
    add("5.3", "Material change", "h-vendor-material-change", "D",
        "A vendor moves your data to a new country and a new subprocessor and does not tell you. The contract required notice of material change. What failed?",
        "Nothing. Country and subprocessor are immaterial", "Your imagination", "A requirement that you notice by yourself", "The notice obligation. Those changes are material",
        "A new country and a new party are the definition of material for this data.")
    add("5.6", "Manager script", "h-manager-script", "C",
        "Managers are not given a script for what to say when someone reports a phish, so responses range from thanks to ridicule. What would standardize the reinforcement?",
        "Nothing. Variety is good", "A ban on manager responses", "A short script that thanks the reporter and routes the message", "A script that names the reporter in the all-hands",
        "The manager's sentence is the reinforcement. Leave it to chance and you will get ridicule.")
    add("5.4", "Limit collection UI", "h-optional-field", "A",
        "A form marks a sensitive field required even though the transaction completes without it. What is the smallest design change that matches minimization?",
        "Make the field optional or remove it", "Add two more sensitive fields", "Require it twice", "Hide the fact that it is stored",
        "Required is a design choice. If the transaction does not need the field, it should not be required.")
    add("5.2", "Risk statement owner", "h-statement-has-owner", "B",
        "A well-written risk statement has no owner. It is admired and not treated. Why is the statement unfinished?",
        "It is finished because it is well written", "Nobody is accountable for treatment", "Admiration is treatment", "Statements should not have owners",
        "A statement without an owner is literature. Treatment needs a person.")
    add("5.5", "Workpaper retention", "h-keep-workpapers", "C",
        "Audit workpapers are deleted as soon as the report is issued. A regulator asks how a conclusion was reached and nobody can show the sample. What retention failed?",
        "The report's font", "A requirement to delete evidence immediately", "Retention of the workpapers for the period you may have to defend the opinion", "The sample, which should have been destroyed first",
        "The opinion is defensible only while the workpapers exist.")
    add("5.1", "New product gate", "h-security-gate", "D",
        "Products launch without a security review because the review is 'advisory' and the launch checklist does not include it. How do you make the review real?",
        "Leave it advisory and complain", "Send a newsletter", "Add a poster", "Put it on the launch checklist so a launch cannot proceed without it or a recorded acceptance",
        "Advisory reviews get skipped. A checklist gate is what makes the review part of launching.")
    add("5.6", "Local threat brief", "h-monthly-threat-brief", "A",
        "Finance receives a five-minute monthly brief of the frauds seen that month, and callback rates improve. Generic annual training had not moved the rate. What is the brief doing?",
        "Putting current, local attacks in front of the people who face them", "Replacing the payment control", "Proving annual training is sufficient", "Collecting passwords",
        "Timely local examples change behavior where a generic annual course did not.")
    add("5.3", "Assess the exit", "h-exit-included-in-assessment", "B",
        "A vendor assessment scores security controls and never asks how you would get the data back. Why is that an incomplete risk view?",
        "Exit is not a risk", "Lock-in and recovery of data are part of the vendor risk", "Getting data back is guaranteed", "Assessments should ignore the end of the contract",
        "A vendor you cannot leave is a risk even if their firewall is fine.")
    add("5.4", "Consent withdrawal", "h-withdraw-as-easy", "C",
        "People can opt in with one click and can opt out only by mailing a letter. Many give up. Which principle is strained?",
        "Opt-out should be harder", "Letters are the modern standard", "Withdrawal should be as easy as the consent was", "One click is invalid",
        "If withdrawal is much harder than consent, the consent is sticky in a way the person did not choose.")
    add("5.2", "Risk after control failure", "h-update-after-test-fail", "A",
        "A control test fails and the risk that depended on that control stays green. What update is required?",
        "The residual risk moves until the control is actually restored", "Nothing", "The test is deleted", "The appetite is lowered quietly",
        "A failed test means the mitigation is not there. The color has to move.")
    add("5.5", "Fieldwork access", "h-audit-access-delayed", "D",
        "Management delays evidence for months and the audit window ends. The report says the control could not be tested. Who owns that limitation?",
        "The auditor, for not inventing evidence", "Nobody", "The printer", "Management. Refusal or delay is the finding",
        "If management withholds evidence, that is the result. You do not invent a pass.")
    add("5.6", "Champion skill", "h-champion-trained", "B",
        "Champions are asked to explain phishing cues and have never been shown the cues themselves. Their advice is wrong. What did the program skip?",
        "A logo for the champions", "Training the champions before asking them to teach", "A rule that wrong advice is fine", "Hiring champions as auditors",
        "A teacher who has not been taught will teach the wrong cue.")
    add("5.1", "Policy acknowledgment", "h-ack-is-not-understanding", "C",
        "Everyone clicks 'I agree' on the policy in three seconds. A later incident shows they do not know the rule. What did the click not prove?",
        "That the file was served", "That a click happened", "That they understood the rule", "That the policy exists",
        "Acknowledgement can prove the file was presented. It does not prove understanding. That takes a better check.")
    add("5.4", "Data subject agent", "h-authorized-agent", "A",
        "A lawyer asks for a client's data and encloses authority from the client. You refuse because the lawyer is not the client, and you also refuse to look at the authority. What should you have done?",
        "Checked the authority and responded to a valid agent", "Ignored all lawyers", "Sent the data to whoever asked first", "Required the client to appear even when a valid agent is allowed",
        "People can act through authorized agents. Refusing to look at the authority is a process failure.")
    add("5.3", "Audit clause cost", "h-audit-at-your-cost", "D",
        "The audit clause makes any audit so expensive and slow that you will never use it. How should you read that clause?",
        "As a strong right", "As a free right", "As identical to a SOC report", "As a weak right. A right you cannot afford to exercise is not much of a right",
        "Practical ability matters. A clause written so you will never use it was written to be unused.")
    add("5.2", "Risk appetite change", "h-appetite-change-recorded", "B",
        "After a product success, leadership quietly tolerates risks they previously forbade, and the written appetite is unchanged. What is the governance problem?",
        "None. Practice need not match writing", "The real appetite moved and the writing did not", "Writing should never change", "Quiet practice is the best control",
        "If practice and the written appetite diverge, nobody knows the real rule. Change the writing or the practice.")
    add("5.6", "Report phishing metrics", "h-separate-sim-and-real", "C",
        "The dashboard mixes simulated reports and real reports so you cannot tell whether real attacks are being reported. What should the metric do?",
        "Mix them so the number is larger", "Count only simulations", "Separate real reports from simulated ones", "Hide real reports",
        "The question you care about is the real attack. Mixing it with drills hides the answer.")
    add("5.1", "Control narrative", "h-narrative-matches-practice", "A",
        "The control narrative says reviews are monthly. Calendars show they are quarterly when they happen at all. What is the audit risk of the narrative?",
        "It describes a control you do not operate", "Narratives are always true", "Quarterly is monthly", "Calendars cannot be evidence",
        "A narrative that overstates the control will be believed until someone looks. Looking is the audit.")
    add("5.5", "Issue linkage", "h-link-issues-to-risks", "D",
        "Audit issues sit in one system and risks sit in another, and nobody connects a failed control to the risk that depended on it. What decision is harder?",
        "None", "The color of the issue", "The auditor's travel", "Seeing how much risk just increased",
        "If the failed control is not linked to the risk, the risk stays green for no reason.")
    add("5.4", "Retention hold release", "h-release-the-hold", "B",
        "A legal hold ends and the data stays forever because nobody told the deletion job. What step is missing?",
        "A new hold", "Release. The end of a hold should return data to the normal retention clock", "Permanent retention after every hold", "Deleting unrelated data first",
        "Holds are temporary. When they end, the ordinary rule resumes. Someone has to say so.")
    add("5.3", "Assess before renewal", "h-renewal-is-a-decision", "C",
        "A vendor renews automatically and the security review is three years old. Why is auto-renewal a risk process problem?",
        "Auto-renewal includes a fresh assessment", "Three years is fresh", "Renewal is a new decision and it is happening without one", "Vendors cannot change in three years",
        "An automatic renewal skips the moment you were supposed to ask whether the risk is still acceptable.")
    add("5.6", "Measure managers", "h-manager-metric", "A",
        "You measure employee click rates and never show managers their team's rate. Managers say security owns the clicks. What would transfer ownership?",
        "Give managers their team's rate and ask what they will change", "Hide the rate", "Publish individual names", "Stop measuring",
        "What you show to a manager becomes their problem. A hidden rate stays yours.")
    add("5.2", "Risk delete", "h-do-not-delete-realized", "D",
        "A risk is deleted from the register the week it becomes an incident, so the quarterly report looks cleaner. What was destroyed?",
        "Nothing useful", "A duplicate only", "The incident", "The history that this risk was known and then realized",
        "Deleting the realized risk hides that you knew. The register should show the realization.")
    add("5.1", "Accessible procedures", "h-procedure-at-the-job", "B",
        "The procedure for verifying a vendor is stored in a system the payroll clerk cannot open during the verification. They skip the step. Where should the procedure be?",
        "In a system they cannot open", "At the point of the job, in a form they can use while they work", "In a binder in another city", "Only in the policy office",
        "A procedure that is unreachable at the moment of the task will be skipped.")
    add("5.5", "Ethics", "h-auditor-independence-gift", "C",
        "The team being audited pays for the auditor's family holiday. The opinion is clean. What threat to independence is obvious?",
        "None. Holidays are scope", "Familiarity only", "A financial incentive to be kind", "A technical limitation",
        "A gift of that size is a reason to doubt the opinion. Independence includes not being paid on the side by the audited team.")
    add("5.4", "Children delete", "h-child-deletion", "A",
        "A parent asks you to delete a child's account and you require the child to log in and confirm, which the parent cannot do. The rule allows the parent to act. What is the defect?",
        "The process blocks the person who is allowed to act", "The parent is never allowed", "Deletion is forbidden for children", "Login by the child is the only lawful path everywhere",
        "If the parent is the lawful actor, the process has to let the parent act.")
    add("5.6", "Sim after control change", "h-sim-after-callback", "B",
        "You add a callback rule and never simulate a vendor-bank change again. Six months later you do not know whether the rule is used. What would tell you?",
        "Hope", "A simulation that requires the callback and measures whether it happens", "A count of posters", "The original training video",
        "A rule you do not rehearse will be skipped under pressure. The simulation is the rehearsal.")
    add("5.3", "Owner of vendor", "h-vendor-owner", "C",
        "A vendor is critical and the person who signed the contract left. Nobody watches their SOC reports. What role is empty?",
        "The vendor's CEO", "A shared inbox with no duty", "An internal owner of that vendor relationship", "The auditor of a different company",
        "Critical vendors need an internal owner. A departed signer is not an owner.")
    add("5.2", "Risk workshop frequency", "h-workshop-after-change", "A",
        "The only risk workshop is annual. A major new product launched and was never discussed. When else should a workshop or an update happen?",
        "When the business changes in a material way, not only on the anniversary", "Never. Annual is a ceiling", "Only after an incident you hide", "When a poster is printed",
        "Material change is a reason to update the register. The calendar is not the only trigger.")
    add("5.4", "Data quality owner", "h-wrong-address-notices", "D",
        "Legal notices go to old addresses and people never receive them. Who has the problem?",
        "Nobody. Notices are symbolic", "The post office alone", "The font", "The owner of the address data. Accuracy is the control",
        "If you know addresses are wrong and you still send notices, the notice program is failing.")
    add("5.1", "Sanction record", "h-record-the-sanction", "B",
        "Policy breaches are handled informally and not recorded. A repeat offender looks like a first offender. What does the missing record hide?",
        "Nothing", "The repeat. You cannot see the pattern or show consistent consequences", "A technical CVE", "The offender's favorite color",
        "Without a record, every offense is the first and consistency cannot be shown.")
    add("5.5", "Scope of reliance", "h-rely-on-soc", "C",
        "You rely on a vendor SOC report for your own audit and do not read the exceptions. One exception is the control you are relying on. What did you skip?",
        "The cover page", "The logo", "Reading the exceptions. Reliance includes the carve-outs", "A duty to ignore exceptions",
        "The opinion is qualified by the exceptions. Relying on the cover is not relying on the report.")
    add("5.6", "Phish trends to managers", "h-trend-to-manager", "A",
        "One team's failure rate rises for three months and the manager is never told. What reporting loop is missing?",
        "A trend to the manager who can change the local behavior", "A public list of names", "A decision to wait a year", "A report only to the people who already passed",
        "Three months is a trend. The manager is the person who can act on it.")
    add("5.2", "Risk name", "h-name-the-asset", "D",
        "A risk says 'systems might fail' and does not name a system. Why can nobody treat it?",
        "Because it is specific", "Because every system is the same", "Because treatment does not need a target", "Because there is no asset, no owner, and no event to act on",
        "A risk that names nothing cannot be assigned. Name the system and the event.")
    add("5.4", "Consent record", "h-record-consent", "B",
        "You rely on consent and cannot show when a person consented or to what text. A regulator asks. What is missing?",
        "A new purpose", "A record of the consent", "A louder checkbox", "A decision that consent does not need evidence",
        "If consent is the basis, you have to be able to show it. Memory is not a record.")
    add("5.3", "Assess change", "h-reassess-on-change", "C",
        "A vendor you assessed for email hosting now offers to host your health records, and the team reuses the email assessment. Why is that reuse wrong?",
        "Email and health records are the same risk", "Assessments are universal", "The data and the service changed. The old assessment does not cover the new use", "Health records are lower risk",
        "A new data class is a new assessment. The old one is a starting point at best.")
    add("5.1", "Operates the policy", "h-policy-owner-operates", "A",
        "A policy has a named owner who does not know they are the owner and has never read the exceptions. What is the practical state?",
        "The policy is unowned in practice", "The policy is well operated", "Naming is sufficient even if the person is unaware", "Exceptions manage themselves",
        "An owner who does not know they own it will not operate it. The name is not the work.")
    add("5.5", "Fraud data", "h-use-incident-data", "D",
        "Payment fraud incidents are not given to the audit team that reviews the payment control. The audit finds the control effective. What input was missing?",
        "A slogan", "A clean opinion", "More comfort", "The incidents. They are evidence the control is not operating as described",
        "Incidents are audit evidence. Hiding them from the audit produces a polite wrong opinion.")
    add("5.6", "Callback number source", "h-directory-number", "B",
        "The verification number for a vendor must come from somewhere the attacker did not just email. Which source meets that?",
        "The signature block of the requesting email", "The vendor record already in your system", "A number the requester texts you after you ask", "A number in the PDF they attached",
        "The record you already hold is outside the attacker's message. Anything in the message is inside it.")
    add("5.2", "Risk heat color", "h-color-without-treatment", "A",
        "A heat map is all green because every high risk was recolored without a new control before a board meeting. What should the board ask?",
        "What changed in the real world, not only in the color", "Nothing. Green is the goal by recoloring", "For a darker green", "For the colors to be randomized",
        "Recoloring is not treatment. The board should ask what control changed.")
    add("5.4", "Subject access search", "h-search-all-stores", "C",
        "An access request is answered from the main database only. A second system and a vendor also hold the person's data. Why is the answer incomplete?",
        "The main database is always complete", "Vendors are exempt from access requests", "The request covers the person, not one database", "Second systems are not processing",
        "The right follows the person. Every store you control or direct has to be searched.")
    add("5.3", "Security scorecard limit", "h-scorecard-not-enough", "D",
        "A one-number vendor score from a public website is used as the entire assessment for a vendor hosting health data. What is the limit of that number?",
        "It is a full audit", "It includes your contract terms", "It tests your tenant", "It is an outside signal, not a review of how they will hold your data",
        "A public score can be a lead. It is not a health-data assessment or a contract.")
    add("5.1", "Communicate change", "h-tell-people-policy-changed", "B",
        "A policy changes the rule for vendor payments and the people who pay vendors are not told. They follow the old rule. What failed?",
        "The old rule, which updated itself", "Communication of the change to the people who perform it", "The idea of changing policy", "A technical control that reads minds",
        "A change that is not communicated is a change in a drawer. The performers still have the old rule.")
    add("5.6", "Sim consent", "h-do-not-punish-report", "A",
        "After a simulation, the people who reported it are told they created work for security. Reports fall the next month. What did the message teach?",
        "That reporting is a nuisance", "That reporting is valued", "Nothing", "That simulations are real incidents",
        "If you tell people they created work, they will stop creating it. That includes the real reports.")
    add("5.5", "Control frequency", "h-frequency-tested", "C",
        "A control is described as daily and the evidence shows it ran monthly. The tester marks it effective because it ran at least once. What did they fail to test?",
        "Whether it ever ran", "The existence of a calendar", "Whether it ran at the frequency the design requires", "A monthly control described as monthly",
        "Frequency is part of the design. Once is not daily.")
    add("5.2", "Risk workshop bias", "h-loudest-voice", "D",
        "A workshop's ratings match the most senior person's first opinion and nobody disagrees. A quiet analyst later proves the rating was wrong. What was the method missing?",
        "A senior person", "A single opinion", "Faster agreement", "A way for dissent to be heard before the rating is locked",
        "A workshop that cannot disagree with the senior person is not a workshop. It is a speech.")
    add("5.4", "Breach log retention", "h-keep-breach-record", "A",
        "You handle a small breach correctly and then delete the record of the decision. A year later you cannot show what you decided. What should have been retained?",
        "The decision record", "Nothing", "Only the attacker's name", "The deleted emails of unrelated people",
        "The decision is part of compliance. If you delete it, you cannot show the handling.")
    add("5.3", "Parallel vendor", "h-single-source", "B",
        "One vendor is the only source of a control you need during an incident, and they are themselves down during a widespread outage. What did the design assume?",
        "That concentration is fine", "That the vendor would be up whenever you needed the control", "That a single source is a tested failover", "That incidents do not involve vendors",
        "A control that depends on one vendor fails when that vendor fails. The assumption was their availability.")
    add("5.1", "Policy test", "h-ask-the-operator", "C",
        "You want to know whether a policy is operating. Which test is stronger than reading the policy?",
        "Reading it again", "Asking the author if it is good", "Asking an operator to show the last time they did the required act", "Admiring the formatting",
        "Operation is visible in the last performance. The document is the design.")
    add("5.6", "Update cues", "h-new-cue", "A",
        "Attackers stop using attachments and start using phone callbacks. Training still shows only attachments. What update is due?",
        "Add the callback pattern to the training and the simulations", "Remove all training", "Teach only attachments more loudly", "Assume people will generalize without help",
        "Cues change. Training that keeps the old cue trains people for the last war.")
    add("5.5", "Issue severity consistency", "h-same-issue-different-rating", "D",
        "Two auditors rate the same missing review differently, one high and one low, with no criteria. What would make the ratings consistent?",
        "Whichever auditor is louder", "A coin flip", "A ban on ratings", "Written criteria for severity",
        "Without criteria, severity is a mood. Criteria make two auditors land in the same place.")
    add("5.2", "Risk after near miss", "h-near-miss-likelihood", "B",
        "A near miss shows the event is easier than the register's 'rare' rating. What should happen to the likelihood?",
        "It should stay rare because the worst did not happen", "It should be reconsidered upward", "It should become zero", "It should be deleted",
        "A near miss is evidence the event is available. Rare was a guess that just got data.")
    add("5.4", "Portability", "h-provide-a-copy", "C",
        "A person asks for their data in a format they can take to another service. You offer a paper summary that cannot be imported anywhere. What is weak?",
        "The request", "The person", "The format. Portability means a usable copy", "The idea of copies",
        "A paper summary that cannot be reused does not meet a portability right.")
    add("5.3", "Assess subprocessors", "h-you-can-object", "A",
        "A contract lets you object to a new subprocessor before your data is sent to them. The vendor adds one and gives you no notice. Which right was denied?",
        "The right to object before the new party gets the data", "A right that does not exist", "The right to ignore subprocessors", "A right to set their prices",
        "The objection right is useless without notice. No notice is the breach of that clause.")
    add("5.1", "Living risk committee", "h-committee-quorum", "D",
        "The committee that accepts high risks has not met in a year because it cannot get a quorum. High risks are accepted by email among friends instead. What is the failure?",
        "Quorum is optional", "Email among friends is the charter", "A committee that does not meet is healthy", "The formal path is dead and an informal path replaced it",
        "If the committee cannot meet, fix the committee. Do not replace it with friends on email.")
    add("5.6", "Real callback drill", "h-time-the-callback", "C",
        "You measure whether finance completes a callback, and the average time is longer than the attacker's deadline in the real notes. What does that tell you?",
        "The callback is fast enough", "Deadlines do not matter", "The control is slower than the attack it is meant to stop", "You should shorten the training video",
        "A control that finishes after the attacker needed an answer is a control that will be skipped.")
    add("5.4", "Inventory review", "h-inventory-review-cycle", "A",
        "The processing inventory is reviewed never. New systems are added monthly. How current is the inventory?",
        "It is falling behind every month", "It is current by default", "Monthly systems update the inventory magically", "Review is unnecessary if the first version was good",
        "A monthly change with no review means the inventory is a month wrong, then two, then twelve.")
    add("5.2", "Treatment type", "h-accept-after-mitigation-fails", "B",
        "A mitigation fails and is not repaired. The risk is left as 'mitigated' because that was the original strategy. What should the strategy field say until a new control works?",
        "Mitigated", "Not mitigated. The treatment failed", "Avoided", "Transferred",
        "A failed mitigation is not a mitigation. The field has to say what is true now.")
    add("5.5", "Report distribution", "h-audit-report-audience", "D",
        "A detailed audit report with system names goes to a wide mailing list that includes vendors. What should have limited the distribution?",
        "Nothing. Audit reports are public", "The vendors' curiosity", "A requirement to include attackers", "Need to know. System detail is not for every vendor on a list",
        "Audit reports are sensitive. The audience is part of the control.")
    add("5.3", "Assess evidence", "h-evidence-not-slides", "C",
        "A vendor assessment accepts a slide deck of security claims and no evidence. A later breach shows the slides were aspirational. What should the assessment have required?",
        "More slides", "A better font", "Evidence: a report, a config, or a test", "A verbal tour",
        "Slides are claims. Assessments that accept only slides are marketing reviews.")
    add("5.6", "No-blame report", "h-no-blame-real", "A",
        "The policy says reporting is no-blame, and a manager disciplines a reporter. What must leadership do if they want the policy to be believed?",
        "Reverse the discipline and show that the policy is real", "Add the words no-blame again", "Discipline the next reporter faster", "Remove the policy",
        "A single punishment teaches the real policy. Reversing it is how you teach the written one.")
    add("5.1", "Resource versus scope", "h-shrink-scope", "B",
        "You cannot staff the control the policy requires. Leadership will not fund it and will not change the policy. Which honest options exist?",
        "Pretend", "Fund it or change the policy. Pretending is not a third option", "Ignore both and hope", "Audit it as if it operated",
        "An unfunded, unchanged requirement will be violated. Honesty is funding or rewriting.")
    add("5.4", "Purpose test", "h-ask-why-this-field", "C",
        "For each field on a new form, privacy asks why it is needed and what happens if it is omitted. The team cannot answer for three fields. What should happen to those three?",
        "They stay, because the form has room", "They are marked required", "They are removed or given a real purpose before launch", "They are collected and the question is repeated after launch",
        "A field without a purpose does not ship. The question is the control.")
    add("5.2", "Risk velocity report", "h-fast-risk-first", "A",
        "Two risks have equal impact. One is slow and well monitored. One is fast and unmonitored. Which do you brief first and why?",
        "The fast unmonitored one, because you will not see it coming", "The slow one, because slow means severe", "Neither", "The one with the better writing",
        "Speed plus blindness is the urgent combination. Equal impact does not mean equal urgency.")
    add("5.5", "Retest sample", "h-retest-the-failed-item", "D",
        "A finding was that reviews for privileged roles were missing. The retest samples non-privileged reviews and passes. What is wrong with the retest?",
        "It was too focused", "Non-privileged reviews are the finding", "Retests should change the subject", "It did not test the population that failed",
        "A retest of a different population is a new audit, not a retest.")
    add("5.3", "Owner reviews report", "h-owner-reads-soc", "B",
        "SOC reports arrive and are filed unread. An exception about logging sits in one of them for a year. Who should have read it?",
        "Nobody", "The internal owner of that vendor", "The mail room only", "The attacker",
        "A report that is filed unread is not monitoring. The owner reads the exceptions.")
    add("5.6", "Team-specific cue", "h-cue-card", "C",
        "Payroll is given a one-page card: the callback steps and the number source. Generic training remains for everyone else. Why is the card reasonable?",
        "Cards replace all controls", "Everyone should memorize forty pages", "The people who pay vendors need the steps in front of them", "Cards are a policy exception",
        "The card is the procedure at the point of work. Generic training will not be remembered at the moment of payment.")
    add("5.4", "Stop collection", "h-stop-unused-field", "A",
        "A field has not been used for a year and is still required on the form. Minimization says what?",
        "Stop collecting it", "Keep it for tradition", "Require it twice", "Copy it to a new system",
        "A year without a use is a year without a purpose. Stop collecting it.")
    add("5.1", "Board asks", "h-board-question", "D",
        "The board never asks a question about security and always accepts the packet in silence. Management stops sending bad news. What dynamic is that?",
        "Healthy oversight", "A sign the packet is too clear", "Proof there is no risk", "Oversight that does not ask questions will eventually not be told the truth",
        "If questions are unwelcome, bad news stops arriving. Oversight includes the question.")
    add("5.2", "Treatment complete", "h-done-means-operating", "B",
        "A treatment is marked done on the day the project is funded, before the control is built. When is it actually done?",
        "When it is funded", "When the control is operating and can be tested", "When a slide says done", "When the risk is renamed",
        "Funding is a start. Done means the control works.")
    add("5.5", "Independent sample", "h-pick-your-own-sample", "C",
        "The audited team chooses the sample and hands it to the auditor. The sample looks perfect. What independence is missing?",
        "None. The team should choose", "A perfect sample is suspicious only if it is imperfect", "The auditor should choose the sample from the population", "The team is the auditor",
        "If the audited team picks the sample, they pick the result. The auditor selects.")
    add("5.3", "Time to assess", "h-no-rubber-stamp", "A",
        "A business owner wants a vendor approved today and the assessment normally takes three weeks. They ask security to stamp it. What is the honest response?",
        "No. Approval follows the assessment, or an explicit risk acceptance by someone with authority", "Yes. Stamps are the assessment", "Approve and assess next year", "The business owner can stamp security approval",
        "A stamp is not an assessment. The shortcut is an acceptance, and it has to be made by someone who may accept it.")
    add("5.6", "Lessons to training", "h-incident-to-curriculum", "D",
        "A fraud succeeds and the training team is never told how it worked. Next year's training is unchanged. What feed is missing?",
        "A feed of jokes", "A feed of unrelated CVEs", "A feed of attendance sheets", "A feed from incidents into the training content",
        "Training that does not hear about incidents cannot teach them.")
    add("5.4", "Default share", "h-default-private", "B",
        "A collaboration tool shares new folders with the whole company unless the user changes a setting. Most users do not. What is the privacy-by-default fix?",
        "Share with the whole company and hope", "Default the folder to the smallest group and let users widen it", "Remove the setting", "Share with the internet",
        "The default is what you will get. The smallest group is the safer default.")
    add("5.1", "KRI to committee", "h-kri-pack", "C",
        "A committee asks for three numbers that show whether privileged access is under control. Which set answers that?",
        "Three slogans", "The cafeteria budget", "Aged privileged access without an owner, leavers still enabled, and reviews overdue", "The number of posters",
        "Those three numbers move when the control moves. Slogans and posters do not.")
    add("5.2", "Scenario likelihood", "h-do-not-fake-precision", "A",
        "Someone assigns a flood a probability of 3.27 percent with no data, so the ALE looks scientific. What is the better label?",
        "A guess, presented as a guess, or a range", "A measurement", "A fact because it has decimals", "A SOC report",
        "Decimals do not create data. False precision is worse than a stated guess.")
    add("5.5", "Report facts", "h-separate-fact-and-opinion", "D",
        "An audit report mixes 'we saw no tickets' with 'the team is lazy' in the same sentence. What should be split?",
        "Nothing", "The page number", "The logo", "The observed fact and the judgment",
        "Facts can be checked. Judgments about character cannot. Keep them apart.")
    add("5.3", "Renew or exit", "h-decision-record-renewal", "B",
        "A renewal is signed and there is no note of the security review that accompanied it. What is missing?",
        "A new logo", "A record that someone looked at the current risk and decided to continue", "A rule that renewals are not decisions", "A longer term so reviews are rarer",
        "Renewal is a decision. Decisions get recorded.")
    add("5.6", "One page", "h-one-page-rule", "C",
        "The payment rule is buried on page 40 of a policy. Clerks miss it. Moving it to a one-page desk card reduces errors. What did the move change?",
        "The legal meaning only", "Nothing", "Whether the rule was present at the moment of the task", "The risk appetite",
        "A rule on page 40 is not present when someone is paying a vendor. The card is.")
    add("5.4", "Who is the subject", "h-employee-and-customer", "A",
        "The privacy program covers customers and ignores employees, and employee monitoring is expanding. What population was omitted?",
        "Employees. They are data subjects too", "Nobody. Employees are not people", "Customers, who were covered", "Vendors only",
        "Employee data is personal data. A customer-only program misses the monitoring.")
    add("5.1", "Speak-up metrics", "h-time-to-acknowledge", "B",
        "Speak-up reports are acknowledged in six weeks. People say the line is a black hole. Which metric would show improvement?",
        "How long the report can sit", "Time to acknowledgement and time to a real response", "The number of unanswered reports, hidden", "How polite the black hole is",
        "A black hole is a response-time problem. Measure the time.")
    add("5.2", "Treatment priority", "h-outside-appetite-first", "D",
        "The team has ten treatments. Three risks are outside appetite and seven are inside. Which three are first?",
        "The easiest seven", "The newest writing", "Whichever is internal politics", "The three outside appetite",
        "Outside appetite is the definition of not allowed to sit. Those are first.")
    add("5.5", "Evidence of review", "h-review-signature-and-date", "C",
        "An access review is a spreadsheet with no date and no reviewer. The owner says it happened. What would make it evidence?",
        "The owner's memory", "A blank spreadsheet", "A date, a reviewer, and the decisions made", "A copied file name",
        "A review without a reviewer and a date did not happen in any way you can show.")
    add("5.3", "Incident cooperation test", "h-tabletop-with-vendor", "A",
        "You have never practiced a breach call with a critical vendor. The contract has a phone number. What would make the number real?",
        "A joint exercise that uses the number and the notice path", "A longer contract", "Assuming the number works", "A marketing webinar",
        "A joint exercise is how you learn the number is a fax and the notice path is a person on leave.")
    add("5.6", "Local rule card", "h-card-matches-policy", "B",
        "A desk card says 'call any number in the email.' The policy says 'call the number on file.' Staff follow the card. Which document has to change?",
        "The policy, so it matches the weaker card", "The card, so it matches the policy", "Neither. Conflict is useful", "Both, into a third contradictory version",
        "The card is what people follow. It has to be the same rule as the policy.")
    add("5.4", "Subject access delay", "h-delay-excludes-time", "D",
        "You take 200 days to answer an access request and say the clock paused whenever you were busy. The rule does not allow that pause. What is the violation?",
        "Answering at all", "Having a clock", "Being busy, which is an exemption", "Missing the deadline. Busyness is not a pause",
        "The clock runs while you are busy. That is why the deadline exists.")
    add("5.1", "New control owner training", "h-owner-trained", "C",
        "A new control owner inherits a standard and is not shown how to run the review. The review stops. What onboarding failed?",
        "The standard, which should run itself", "The previous owner's memory, which should have been enough", "Handover of the actual task, not only the title", "A need for owners to invent the process",
        "A title without a handover drops the control. The task has to be shown.")
    add("5.2", "Risk accepted by default", "h-default-accept", "A",
        "Risks that nobody triages for 90 days are treated as accepted. What is wrong with that default?",
        "Silence is not a decision by someone with authority", "Silence is the best acceptance", "90 days is a committee", "Untouched risks are mitigated",
        "Acceptance is an act. A timer is not an approver.")
    add("5.5", "Report clarity", "h-plain-finding", "B",
        "A finding is written so the owner cannot tell what to change. The auditor says the prose is professional. What quality is missing?",
        "Length", "A clear condition, criteria, cause, and effect", "More adjectives", "A Latin summary",
        "A finding is a change order. If the owner cannot tell what to change, it is not done.")
    add("5.3", "Data return format", "h-usable-export", "C",
        "On exit the vendor offers a printout of your data and the contract requires a usable electronic export. What is the gap?",
        "Printouts are more portable", "The contract was wrong to ask", "The offered format does not meet the usable export", "Paper is the native format of every system",
        "Usable means you can load it somewhere else. A printout is a scrapbook.")
    add("5.6", "Champion feedback", "h-champion-questions-answered", "A",
        "Champions send questions and never hear back. They stop sending them. What service level would keep the network alive?",
        "A response time that is short enough that sending a question feels worthwhile", "No responses, to encourage independence", "A yearly postcard", "A public correction of the champion",
        "A network that gets silence will go silent. Response time is the product.")
    add("5.4", "Map updates", "h-map-on-change", "D",
        "The data-flow map is updated annually. A new vendor was added last month and receives health data. The map does not show them. What trigger is missing?",
        "An annual-only rule", "A ban on updates", "A rule that maps ignore vendors", "An update on change, not only on the anniversary",
        "A map that waits a year will be wrong for a year. New flows update the map.")
    add("5.1", "Conflict register", "h-conflict-of-interest-register", "B",
        "The person who selects vendors also owns a vendor and nobody has to declare that. What register is missing?",
        "A register of CVE numbers", "A conflict-of-interest register with a duty to declare", "A register of posters", "A register of favorite vendors",
        "Undeclared conflicts bend procurement. The register and the duty are the control.")
    add("5.2", "Risk taxonomy", "h-same-word-different-meaning", "C",
        "One team uses 'high' to mean 'could stop payments' and another uses 'high' to mean 'we are annoyed.' The heat map adds them. What is broken?",
        "Nothing. High is high", "The colors", "The scale. The same word does not mean the same thing", "The printer",
        "A shared scale is what makes two teams' highs comparable. Without it the map is nonsense.")
    add("5.5", "Fieldwork timing", "h-test-the-period", "A",
        "An opinion covers January through December. All testing was done in January. What part of the period is thinly supported?",
        "February through December", "January", "The opinion's font", "None. One month proves a year",
        "A year-long opinion needs evidence across the year, or a clearly stated limit.")
    add("5.3", "Vendor tier review", "h-tier-review", "D",
        "A vendor was tiered low when they held no data and is now the identity provider. The tier never changed. What review was missed?",
        "None. Tiers are permanent", "A review of the cafeteria", "A review that lowers them further", "A retier when their role changed",
        "Tier follows the role. Identity hosting is not the old tier.")
    add("5.6", "After action training", "h-debrief-to-team", "B",
        "A fraud is stopped and only the security team hears the debrief. The clerks who almost paid never hear it. Who needed the debrief?",
        "Only security", "The clerks, because they will see the next one", "Nobody", "The attacker",
        "The debrief is training. The audience is the people who will face the next fraud.")
    add("5.4", "Lawful basis record", "h-basis-per-processing", "C",
        "Every processing activity is listed with no lawful basis. A regulator asks the basis for one of them. What cannot be answered?",
        "The server name", "The font", "Why that processing is allowed", "The backup time",
        "The basis is the answer to 'why are you allowed.' A blank column is a blank answer.")
    add("5.1", "Speak-up quality", "h-investigate-the-report", "A",
        "Speak-up reports are acknowledged and never investigated. People notice. What completes the path?",
        "An investigation and an outcome, not only an acknowledgement", "A faster acknowledgement and the same silence", "A public posting of the reporter", "Deleting the report after acknowledgement",
        "Acknowledgement without investigation is a polite black hole.")
    add("5.2", "Risk owner skill", "h-owner-understands", "D",
        "A risk owner cannot explain the risk they own or the control. They signed the register. What is the signature worth?",
        "Full understanding", "Proof the control works", "A substitute for a briefing", "Little. Ownership includes understanding the risk you signed",
        "A signature without understanding is how risks are accepted by accident.")
    add("5.5", "Criteria", "h-criteria-first", "B",
        "An auditor starts testing before agreeing what 'effective' means. Halfway through, management disputes the criteria. What should have been agreed first?",
        "The findings", "The criteria", "The opinion", "The lunch",
        "Criteria first. Otherwise you are testing against a standard you invent midstream.")
    add("5.3", "Breach simulation", "h-vendor-sim", "C",
        "You have a breach-notice clause and have never simulated it with the vendor. The clause says 24 hours. What do you not know?",
        "The clause's font", "That 24 hours is a long time", "Whether they can actually notice you in 24 hours", "That simulations are breaches",
        "A 24-hour clause is a hope until you have seen them hit it.")
    add("5.6", "No shared inboxes for reports", "h-report-to-person", "A",
        "Phish reports go to a shared inbox that everyone assumes someone else reads. What ownership change fixes the behavior?",
        "A named queue owner and a backup, with a clock", "A second shared inbox", "A rule that everyone owns it", "A rule that nobody must read it",
        "Shared ownership of a queue is no ownership. Name a person and a clock.")
    add("5.4", "Children ads", "h-no-profile-children", "D",
        "A product builds advertising profiles of children because the adult product does that. A rule forbids profiling children. What has to be different in the child's experience?",
        "Nothing. Consistency matters more than the rule", "More profiling, so the model is accurate", "A hidden profile", "No profiling. The child's path is not the adult path",
        "The rule is the difference. The adult feature does not get copied.")
    add("5.1", "Resource ask", "h-ask-is-specific", "B",
        "Security asks the board for 'more budget' with no tie to a risk outside appetite. The board says no. What would have been a better ask?",
        "A larger vague number", "The specific control, the risk it changes, and the cost", "A threat to resign", "A CVE list with no ask",
        "Boards fund a change in risk. They do not fund a mood.")
    add("5.2", "Treatment dependency", "h-treatment-depends-on-hire", "C",
        "A treatment depends on hiring someone, and the hire is frozen. The treatment is still 'on track.' What is the truthful status?",
        "On track", "Done", "Blocked. The hire freeze stopped it", "Transferred",
        "A treatment that depends on a frozen hire is blocked. On track is a lie.")
    add("5.5", "Repeat of advice", "h-advisory-versus-finding", "A",
        "An auditor raises the same concern three years running as 'advisory' because management dislikes findings. The condition is unchanged. What should it be?",
        "A finding. Repeating advisory items that do not change are findings in disguise", "A compliment", "A deleted note", "Out of scope",
        "Advisory is for improvements. A repeated unfixed condition that matters is a finding.")
    add("5.3", "Data category", "h-tell-vendor-the-category", "D",
        "You send health data to a vendor who thought they were hosting cafeteria menus, because nobody told them the category. Their controls match menus. What did you fail to specify?",
        "The menu", "The logo", "The invoice", "The category of data. Their control set was for a different category",
        "Vendors cannot protect what you did not name. Category is the requirement.")
    add("5.6", "Manager toolkit", "h-toolkit", "B",
        "Managers ask what to do when a report arrives and are told 'use judgment.' Judgment has produced ridicule and praise at random. What should they be given?",
        "More judgment", "A short toolkit: thank, route, do not investigate, do not punish", "A warning not to respond", "A public scoreboard",
        "Judgment without a script produces random reinforcement. The toolkit is the script.")
    add("5.4", "Map owner signoff", "h-map-signed", "C",
        "A data-flow map is drawn by an intern and never confirmed by the system owners. A major flow is missing. What confirmation was skipped?",
        "The intern's confidence", "A prettier diagram", "Sign-off by the people who run the systems", "A ban on maps",
        "The people who run the systems know the flows. A map they have not confirmed is a guess.")
    add("5.1", "Policy lessons", "h-policy-after-incident", "A",
        "An incident shows the policy allows a dangerous practice. The policy is not changed. The same practice continues. What should the incident have produced?",
        "A policy change or a recorded decision to keep the practice", "Nothing", "A new incident", "A poster that contradicts the policy",
        "If the policy allows the thing that hurt you, the policy is part of the incident.")
    add("5.2", "Risk retired", "h-retire-the-risk", "D",
        "A product is shut down and its risks remain on the register as if it still ran. What cleanup is due?",
        "None. Risks are forever even after the product is gone", "A higher score", "A new product so the risks stay valid", "Retire the risks that no longer exist and keep the record of why",
        "A register of dead products hides the live ones. Retire the risks and keep the history.")
    add("5.5", "Fieldwork note", "h-note-the-exception", "B",
        "A tester sees a control fail once and does not write it down because the owner promises it is rare. The report says the control operated. What note was missing?",
        "A note that it never failed", "The exception that was observed", "A promise", "A blank workpaper",
        "The failure you saw is the evidence. A promise that it is rare does not erase the note.")
    add("5.3", "Right metrics", "h-vendor-kri", "A",
        "You want an early sign a critical vendor is getting worse between SOC reports. Which indicator is a reasonable KRI?",
        "Missed breach-notice drills, rising support breaches, or failed backup tests they are contractually obliged to tell you", "Their stock price alone", "The color of their booth", "How much you like the account manager",
        "KRIs are observable and tied to the duty. Charm is not a KRI.")
    add("5.6", "One behavior", "h-pick-one-behavior", "C",
        "A campaign tries to change twenty behaviors in one month and none of the metrics move. What is the better design?",
        "Forty behaviors", "A slogan that covers twenty", "One behavior, measured, for a period long enough to see a change", "No measurement",
        "Twenty behaviors is a poster. One measured behavior is a program.")
    add("5.4", "Subject authentication", "h-weak-auth-for-request", "B",
        "Anyone who knows a customer's email address can obtain their full file by emailing that address from a lookalike. What control failed on the request path?",
        "The file's existence", "Authentication of the requester", "The customer's name spelling", "A need for faster sending",
        "Knowing an email address is not identity. The request path has to authenticate the person.")
    add("5.1", "Annual acknowledgment", "h-ack-after-change", "D",
        "People acknowledge the policy once when hired and never again. The policy changes twice a year. What acknowledgement is missing?",
        "The original click", "A rule that one click covers a career", "A ban on changes", "Acknowledgement of material changes, not only of the first version",
        "The version they acknowledged is not the version in force. Material changes need a new acknowledgement.")
    add("5.2", "Risk committee pack", "h-pack-is-late", "A",
        "The committee receives the risk pack during the meeting and is asked to accept three high risks on the spot. What is wrong with the timing?",
        "They cannot have read it. Acceptance becomes a rubber stamp", "Packs should be surprises", "High risks should be accepted unread", "Meetings are for first sight of the material",
        "A pack that arrives in the room is not oversight. Send it in time to be read.")
    add("5.5", "Systemic recommendation", "h-one-recommendation", "C",
        "Ten findings share one cause and the report lists ten actions that do not mention the cause. What recommendation is missing?",
        "Ten more actions", "A recommendation to retrain each person separately", "One action on the shared cause", "A recommendation to close them all administratively",
        "Fixing the cause once is the recommendation. Ten local patches will regrow.")
    add("5.3", "Assess the subcontractor", "h-cannot-see-sub", "B",
        "Your vendor will not name a subcontractor who stores the data and will not show you that subcontractor's controls. What can you not claim?",
        "That you like the vendor", "That you have assessed the party who actually stores the data", "That a contract exists", "That the logo is nice",
        "The party who stores the data is the risk. If you cannot see them, you have not assessed the storage.")
    add("5.6", "Practice under pressure", "h-timed-drill", "D",
        "A drill gives people unlimited time and no queue of real work. They pass. On a real Friday they skip the callback because the queue is long. What did the drill fail to include?",
        "Unlimited time", "A quiet room", "A guarantee of transfer", "Pressure and a queue. The real conditions",
        "A drill that removes the pressure that causes the failure will not predict the failure.")
    add("5.4", "Map accuracy test", "h-spot-check-map", "A",
        "You spot-check the data-flow map against a real integration and find a flow the map omits. What does that say about the rest of the map?",
        "It may be incomplete. More checks are warranted", "It is perfect", "Spot checks are invalid", "Omissions prove the map is finished",
        "One omission is a reason to look harder, not a reason to trust the rest blindly.")
    add("5.1", "Sanction fairness", "h-same-breach-same-outcome", "B",
        "Two people commit the same policy breach and receive wildly different outcomes with no written reason. What principle of enforcement is strained?",
        "Severity", "Consistency", "Speed", "Documentation of the policy text only",
        "Inconsistent sanctions teach that the rule is personal. Consistency needs a reason when outcomes differ.")
    add("5.2", "Risk workshop record", "h-dissent-recorded", "C",
        "A workshop rating is unanimous in the notes, but two people said afterward they disagreed and were talked over. What should the notes have held?",
        "Only the unanimous story", "Nothing about disagreement", "The dissent, so the decision is honest", "A revised memory",
        "Dissent is part of the risk. Notes that erase it make the rating look stronger than it was.")
    add("5.5", "Action slippage visibility", "h-slip-visible", "A",
        "Dates slip and the dashboard stays green because green means 'has an owner.' What should green require?",
        "Movement against the date, not merely a name", "An owner only", "A slipped date", "A new date every week",
        "An owner with a slipping date is not green. Green has to mean progress.")
    add("5.3", "Vendor drill", "h-notice-drill-result", "D",
        "A breach-notice drill with a vendor takes two weeks to reach a human. The contract says 24 hours. What is the finding?",
        "The contract is being met", "Drills are breaches", "Two weeks is faster than 24 hours", "The path does not meet the clause. Fix the path or the clause",
        "The drill is the evidence. Two weeks against a 24-hour clause is a failed control.")
    add("5.6", "One metric", "h-choose-the-behavior", "C",
        "You can fund measurement of one behavior this quarter. Finance fraud is your largest loss. What do you measure?",
        "Poster count", "Video completion by people who do not pay vendors", "Whether vendor-bank changes were verified by the people who pay", "How many people liked the training",
        "Measure the behavior tied to the loss. Likes and posters are not that behavior.")
    add("5.4", "Erasure backups", "h-erasure-and-backups-explained", "A",
        "You explain to a person that their data will age out of backups on a stated cycle rather than being instantly purged from every tape. The explanation matches the real cycle. Why is the explanation required?",
        "Because the right is real and the person should know what you actually did", "Because tapes delete themselves when asked", "Because explanations are optional", "Because backups are not your systems",
        "The right includes an honest account of copies. A fairy tale about instant tape deletion is not compliance.")
    add("5.1", "Control owner backup", "h-owner-backup", "B",
        "The only person who can perform a weekly control is on leave and nobody else knows it. The control does not run. What staffing fact was missing?",
        "A single hero", "A trained backup", "A rule that controls pause for holidays", "A longer weekly period of never",
        "A weekly control needs more than one trained person. Leave is predictable.")
    add("5.2", "Appetite metric", "h-measure-appetite", "D",
        "Appetite says no single vendor should be able to stop payments. You have no measurement of whether that is true. What is missing?",
        "A slogan refresh", "A heat map color", "A longer appetite adjective", "A measure: how many vendors can stop payments, reviewed on a schedule",
        "An appetite you do not measure will be violated without anyone noticing.")
    add("5.5", "Source data", "h-population-from-system", "C",
        "The population of admin accounts is exported from the directory, not typed from memory. Why is that the right source?",
        "Memory is complete", "Directories lie and memory does not", "The directory is the system that grants the access", "Exports are less accurate than recollection",
        "The system that grants the right is the population. Memory drops the dangerous accounts.")
    add("5.3", "Shared findings", "h-findings-to-owner", "A",
        "A vendor assessment's findings go to security and not to the business owner who wants to sign. The owner signs without them. What routing failed?",
        "Findings have to reach the person who signs", "Security should hide findings so deals close", "Owners should not see bad news", "Findings are optional attachments",
        "The signer is the decision-maker. A finding they did not see was not part of the decision.")
    add("5.6", "Callback evidence", "h-record-the-callback", "B",
        "Callbacks happen and are not recorded. After a fraud, nobody can show the callback occurred. What would make the control auditable?",
        "A memory of the call", "A record of who called which number and when", "A policy sentence", "A poster",
        "An unrecorded callback cannot be shown later. The record is part of the control.")
    add("5.4", "Notice test", "h-notice-comprehension", "D",
        "You test a privacy notice with ordinary users and they cannot explain what you do with their data. The notice is legally reviewed. What did the user test add?",
        "Nothing. Legal review is comprehension", "Proof the notice is clear", "A reason to lengthen it", "Evidence the notice does not communicate",
        "Legal accuracy and comprehension are different tests. The user test is the comprehension test.")
    add("5.2", "Risk acceptance capacity", "h-accept-with-eyes-open", "C",
        "A risk is accepted with a clear description of the harm and a review date. A second risk is accepted with a blank description. Which acceptance is real?",
        "The blank one, because it is flexible", "Both", "The one that states the harm", "Neither, because acceptance is impossible",
        "You can accept a harm you named. A blank acceptance is a signature on nothing.")
    add("5.1", "Operationalize", "h-standard-to-ticket", "A",
        "A standard requires removal of leavers within one day. The ticketing system has no leaver workflow. What is the missing translation?",
        "The standard was not turned into a workflow that can meet the one day", "A second standard", "A poster", "A longer allowed period hidden in the tool",
        "Standards land in systems. A one-day rule with no workflow will be missed.")
    add("5.5", "Positive observations", "h-do-not-only-find", "B",
        "An audit reports only failures and never states which key controls held. Management concludes everything failed. What would balance the report?",
        "More failures", "A clear statement of the controls that were tested and held", "No opinion", "A ban on mentioning failures",
        "A report of only failures is read as total failure. State what held.")
    add("5.3", "Vendor owner skill", "h-owner-can-read-a-report", "D",
        "The internal owner of a vendor cannot read a SOC report and files it. Exceptions sit untouched. What training or support is missing?",
        "None. Filing is reading", "A course in ignoring exceptions", "A rule that owners should not understand reports", "Enough skill or support to read the exceptions and act",
        "An owner who cannot read the report cannot own the vendor. Give them the skill or a partner who has it.")
    add("5.6", "Sim ethics", "h-no-personal-lure", "C",
        "A simulation uses a fake message about a specific employee's sick child because it will get a click. Why is that a poor choice even if the metric would move?",
        "It is the best practice", "Metrics outrank harm", "The harm to the person is not justified by a training metric", "Personal lures are required",
        "Some lures are cruel. A metric is not a reason to use them.")
    add("5.4", "Data about children employees", "h-dependents", "A",
        "HR holds data about employees' children for benefits. The privacy program says it only covers employees. What data was missed?",
        "The children's data. It is personal data in your systems", "Nothing. Dependents are not people", "Benefits data is not personal", "Children of employees are vendors",
        "If you hold it, it is in scope. The children's records are personal data.")
    add("5.2", "Treatment review", "h-review-the-treatment", "B",
        "A treatment was marked done a year ago and has not been looked at since. The control may have been turned off. What review is due?",
        "None. Done is forever", "A check that the control still operates", "A celebration", "Deletion of the risk with no check",
        "Done last year is not done today. Treatments need a look-back.")
    add("5.1", "Incident to policy", "h-policy-gap-from-incident", "C",
        "An incident exploits a practice the policy does not mention. The policy stays silent. What update is available?",
        "None. Policies cannot learn", "A new incident", "Add the practice to the policy or explicitly accept it", "A poster that bans a different practice",
        "Silence after an incident means you chose the practice by default. Say so, or change it.")
    add("5.5", "Ratings defined", "h-high-means", "A",
        "Two reports use 'high' and mean different things. A reader cannot compare them. What definition is missing?",
        "A shared definition of high, with examples", "A new adjective", "A ban on the word high", "A longer report",
        "Without a definition, high is a mood. Examples make it usable.")
    add("5.3", "Contract owner", "h-obligations-calendar", "D",
        "The contract requires the vendor to send a report every quarter. No one calendars it and the reports do not arrive. What simple control was missing?",
        "A memory", "A hope", "A larger contract", "A calendar and an owner for the obligation",
        "Obligations that are not calendared do not happen. The owner notices the miss.")
    add("5.6", "Team debrief", "h-debrief-no-blame", "B",
        "After a near-miss payment, the team debriefs what cue was missed and changes the script. Nobody is named in the all-hands. What does that preserve?",
        "The blame", "The lesson and the willingness to raise the next near miss", "The attacker's dignity", "The old script",
        "A no-blame debrief keeps the next report coming and still changes the script.")
    add("5.4", "Field dropped", "h-drop-field-everywhere", "C",
        "You stop collecting a field on the form and keep collecting it via an API from a partner. Have you minimized?",
        "Yes. The form changed", "Yes. APIs are exempt", "No. The API is still collection", "Yes. Partners are not you",
        "Minimization follows the data. A second door that still collects it means you did not stop.")
    add("5.2", "Appetite exception", "h-exception-to-appetite", "A",
        "A project asks to exceed appetite once, with a time limit and extra monitoring. The committee records the yes. What is that?",
        "A governed exception", "A quiet violation", "Proof appetite is fake", "A transfer",
        "An exception that is recorded, limited, and monitored is governance. A quiet exceed is not.")
    add("5.1", "Operator feedback", "h-operators-edit-procedure", "D",
        "The people who run a procedure say two steps are impossible and are told not to edit the document. They skip the steps. What should happen?",
        "Punish the skips and keep the impossible steps", "Hide their feedback", "Add more impossible steps", "Change the procedure so the steps can be done, or remove them",
        "A procedure that cannot be performed will not be performed. The operators are the test.")
    add("5.5", "Trend of waivers", "h-waiver-trend", "B",
        "Waivers of a standard double every quarter. Each waiver looks reasonable alone. What does the trend say?",
        "The standard is healthy", "The standard is being replaced by exceptions", "Waivers are decreasing", "The standard should be waived automatically",
        "A doubling trend is the real decision. The standard is no longer the rule.")
    add("5.3", "Assess after incident", "h-reassess-after-vendor-incident", "C",
        "A vendor has a breach that does not include your data, and you do nothing because your data was spared. What reassessment is still wise?",
        "None. Spared means their controls worked", "Cancel the contract automatically without reading", "Ask what failed and whether the same control protects your data", "Ignore their notice",
        "A control that failed for someone else may be the control that protects you. Ask.")
    add("5.6", "Local number list", "h-numbers-offline", "A",
        "The vendor numbers needed for callbacks are only in the mail system. Mail is unavailable during an incident that needs a callback. Where else do the numbers need to live?",
        "In an offline list the clerks can reach", "Only in mail", "In the attacker's signature", "Nowhere",
        "The callback number has to be available when mail is the thing that is wrong.")
    add("5.4", "Purpose and retention together", "h-purpose-ends", "B",
        "The purpose of a marketing list ends when a person opts out. You keep the address for marketing anyway and say retention is five years. What wins?",
        "The five years", "The ended purpose. Retention does not extend a purpose that was withdrawn", "The opt-out, which is a suggestion", "The list size",
        "When the purpose ends, retention for that purpose ends. A generic five years does not revive it.")
    add("5.1", "Test the sanction path", "h-sanction-path-tested", "D",
        "The policy promises sanctions and HR has no procedure for a security violation. A violation occurs and nothing happens. What was unbuilt?",
        "The promise, which is enough", "A poster", "A longer policy", "The path that applies the sanction",
        "A sanction that has no procedure will not happen. The path is the control.")
    add("5.2", "Risk committee challenge", "h-challenge-the-green", "C",
        "Every risk is reported green for a year in a company that had three outages. What question should the committee ask?",
        "How to make the green brighter", "Whether three outages are green", "Why the register does not show the outages", "Whether green is the corporate color",
        "Three outages and a green register cannot both be right. Ask which is wrong.")
    add("5.5", "Population change", "h-population-changed", "A",
        "The population of privileged users doubles after a cloud migration and the audit sample size stays at ten because the plan was copied from last year. What is stale?",
        "The sample relative to the new population", "The migration", "The idea of sampling", "The users",
        "A copied plan does not notice that the population doubled. The sample has to be reconsidered.")
    add("5.3", "Vendor performance", "h-sla-and-security-together", "B",
        "A vendor misses security-report deadlines and meets uptime. The business says the vendor is healthy because uptime is green. What is ignored?",
        "Uptime", "The missed security obligations", "The invoice", "The logo",
        "Uptime is one obligation. A vendor who does not send the security reports is failing a different one.")
    add("5.6", "Champion escalation", "h-champion-escalates-fast", "D",
        "A champion hears that someone is exporting customer lists and waits for the monthly champion call to mention it. What instruction is missing?",
        "Wait for the monthly call for everything", "Do not escalate exports", "Handle it alone", "Exports are an incident path, not a monthly agenda item",
        "Some signals cannot wait for the meeting. The champion needs to know which ones.")
    add("5.4", "Notice of breach to processor", "h-you-tell-processor", "C",
        "You are the controller and you discover a breach in a system you run. A processor also holds the same data. Who needs to know quickly besides the regulator and the people?",
        "Nobody", "Only the public press", "The processor, so they can act on their copies", "The attacker's ISP only",
        "The processor has copies and duties. They cannot act on a breach you hide from them.")
    add("5.1", "Living exception", "h-exception-and-incident", "A",
        "An exception allowed a shared password and that password was the path into an incident. What review is mandatory after the incident?",
        "Whether the exception continues", "A celebration of the exception", "A renewal of the exception with no discussion", "Hiding the exception",
        "The exception was the path. After the incident it has to be re-decided, not silently renewed.")
    add("5.2", "Compare treatments", "h-two-treatments", "B",
        "One treatment costs little and removes most of a risk. Another costs a lot and removes a sliver. The team picks the expensive one because it is impressive. What comparison was skipped?",
        "A comparison of logos", "The reduction in risk per unit of cost", "A comparison of slide length", "None. Impressive is a strategy",
        "Treatments are compared by how much risk they remove for the cost. Impressive is not a strategy.")
    add("5.5", "Speak to operators", "h-talk-to-operators", "D",
        "An auditor only interviews the manager and never the clerk who performs the control. The manager describes a procedure the clerk does not recognize. What evidence was missed?",
        "The manager's confidence", "A second interview with the same manager", "A brochure", "The performer's account",
        "The person who does the control knows what happens. The manager may know the poster.")
    add("5.3", "Material subcontract", "h-you-can-terminate-sub", "C",
        "A contract lets you leave if a subprocessor is unacceptable and the vendor refuses to change. You never look at the list, so you never leave. What process makes the right real?",
        "Ignoring the list", "Assuming every subprocessor is acceptable", "Reviewing the list and using the exit if needed", "A rule that leaving is rude",
        "A termination right unused because nobody reads the list is a right in a drawer.")
    add("5.6", "Measure time and quality", "h-good-report", "A",
        "A report arrives fast and contains the original message. A second report arrives fast and says only 'weird email.' Which one can the SOC use?",
        "The one with the original message", "The one that says weird", "Neither", "Both equally",
        "Speed matters and so does content. 'Weird' is not a report you can act on.")
    add("5.4", "Inventory of vendors", "h-vendor-matches-inventory", "B",
        "The privacy inventory lists three vendors. Accounts payable pays twelve who receive personal data. Which list is the inventory failing to match?",
        "The poster list", "The list of who is actually paid to handle the data", "The lunch list", "The CVE list",
        "If you pay them for a data service, they belong in the inventory. Three versus twelve is the gap.")
    add("5.1", "After-hours authority", "h-weekend-authority", "D",
        "The only person who can accept a weekend risk is unreachable on weekends, and weekend incidents are when the decision is needed. What authority is missing?",
        "A weekday committee", "A rule that weekend incidents wait", "A poster", "A delegate who can decide on the weekend",
        "Authority that is unavailable at the time of the incident is not authority.")
    add("5.2", "Risk statement review", "h-stale-statement", "C",
        "A risk statement still names a data center you closed. People treat the statement as current. What review would catch that?",
        "None. Closed sites should stay in current statements", "A review that never reads the statement", "A periodic read of the actual words against the actual systems", "A new color",
        "Statements rot. Someone has to read the words and compare them to the world.")
    add("5.5", "Action close wrong", "h-close-wrong-issue", "A",
        "An action to fix privileged reviews is closed with evidence of a password-length setting. What is the mismatch?",
        "The evidence is for a different control", "Password length is an access review", "Any evidence closes any action", "The action was about passwords",
        "Evidence has to match the action. A password setting does not show a review happened.")
    add("5.3", "Vendor access review", "h-vendor-accounts-reviewed", "B",
        "Vendor accounts into your network are excluded from access reviews because 'they are not employees.' A vendor account is used in an incident. What exclusion was wrong?",
        "Employees should be excluded", "Vendor accounts are access. They belong in the review", "Incidents do not involve accounts", "Reviews are only for passwords",
        "The review is of access, not of payroll status. Vendor accounts are access.")
    add("5.6", "Story without names", "h-anonymized-story", "D",
        "You want to teach a real internal fraud without creating a villain. What can you publish internally?",
        "The person's name and photo", "Nothing. Real stories are forbidden", "The person's personnel file", "The method and the control change, without the name",
        "The lesson is the method and the control. The name is not required and causes harm.")
    add("5.4", "Map and contract", "h-map-matches-contract", "A",
        "The data-flow map shows a vendor you have no contract with, and the contract list shows a vendor who is not on the map. What do the two gaps mean?",
        "One vendor receives data with no contract. One contract may be stale or the map is missing a flow", "Both lists are perfect", "Contracts are optional when the map is pretty", "Maps should not include vendors",
        "The mismatches are the work. Data without a contract, and a contract without a flow, are both problems.")
    add("5.1", "Resource the review", "h-review-needs-time", "C",
        "Managers are told to review access quarterly and given no time, and the reviews are rubber stamps. What resource is missing?",
        "A better stamp", "More accounts to review in less time", "Time and a smaller, risk-based list so the review can be real", "A rule that stamps are analysis",
        "A rubber stamp is what you get from a review nobody has time to do. Shrink the list or give the time.")
    add("5.2", "Risk after control added", "h-recalc-residual", "A",
        "A strong control is added and the residual risk score is not recalculated, so the register still shows the old high. What update is missing?",
        "Recalculate residual risk now that the control operates", "Leave the old score so the control looks unnecessary", "Delete the control", "Increase the score because a control exists",
        "Residual risk is after the control. An old score hides the improvement and misleads the next decision.")
    add("5.5", "Anonymous tip handling", "h-tip-handler", "B",
        "Tips arrive and are investigated by the person named in the tip. What independence failure is that?",
        "None", "The subject of the tip is the investigator", "Tips should be ignored", "The investigator should be the subject's manager only",
        "The person named cannot investigate themselves. Route the tip elsewhere.")
    add("5.6", "Practice the refusal", "h-practice-saying-no", "C",
        "Staff say they know they should refuse a tailgater and have never practiced the sentence. They freeze in the moment. What practice would help?",
        "A longer policy", "A rule that freezing is success", "Rehearsing the actual sentence and the call to security", "A poster of a locked door",
        "The failure is in the moment. Rehearsing the sentence makes the moment familiar.")
    add("5.3", "Assess before pilot", "h-pilot-is-data", "D",
        "A pilot uses real customer data and is described as 'not production, so no assessment.' Why is that wrong?",
        "Pilots cannot use data", "Assessments are only for slide decks", "Real data is not data in a pilot", "Real customer data makes it production for privacy and security purposes",
        "The label pilot does not change the data. If the data is real, the assessment applies.")
    add("5.4", "Retention of logs privacy", "h-security-logs-schedule", "A",
        "Security logs are kept forever by default while the schedule says one year for that category. What has to give?",
        "The system. It has to be able to delete on the schedule", "The schedule, automatically, because disks are large", "Forever is one year", "The category, which should be renamed forever",
        "Default forever is a choice. The schedule is the duty unless you change the schedule honestly.")
    add("5.1", "Incident authority", "h-who-can-stop-launch", "B",
        "During an incident a product team wants to ship a workaround that disables authentication. Who needs the authority to say no, and where is that written?",
        "The product team alone", "The incident lead or security lead, in the incident plan", "Whoever is loudest", "The customer who has not been asked",
        "Disabling authentication is a risk decision. The plan has to say who can refuse it.")
    add("5.2", "Risk communication", "h-plain-risk", "C",
        "A risk paper uses unexplained scores and the business owner cannot tell what might happen to their process. What rewrite is needed?",
        "More scores", "An appendix of adjectives", "A plain statement of the event and the impact on their process", "A heatmap with no words",
        "The owner has to see the event in their process. Scores without that are private language.")
    add("5.5", "Sample of failures", "h-sample-includes-exceptions", "A",
        "A population includes exceptions and normal items. The sample is drawn only from normal items. What can you not conclude?",
        "Anything about the exceptions", "Anything about the normal items you tested", "That a sample occurred", "That the spreadsheet opened",
        "If exceptions are the risky items, a sample that excludes them avoids the risk.")
    add("5.6", "Vendor fraud cue", "h-vendor-cue-card", "D",
        "The cue for a fake vendor change is 'new bank account plus urgency.' The card on the desk lists that cue and the number source. A fake arrives and the clerk uses the card. What worked?",
        "Luck", "The attacker's patience", "The absence of a process", "The cue was present at the moment of the task",
        "The card was the control at the moment it was needed.")
    add("5.3", "Assess logging", "h-vendor-log-promise", "B",
        "A vendor promises 'industry standard logging' and cannot say how long logs are kept or whether you can obtain them after an incident. What is the promise worth?",
        "A specific retention and access commitment", "Little, until retention and your access are written down", "More than a specific clause", "Proof they have a SIEM",
        "Industry standard is not a number. You need the retention and the right to get the logs.")
    add("5.4", "Children's profiles", "h-no-child-ads", "C",
        "A child's account is excluded from advertising profiles and an adult's is not. Why is the difference defensible?",
        "It is never defensible to treat them differently", "Children should receive more ads", "A specific rule requires the difference", "The systems cannot tell",
        "Where the rule requires a difference, the child's path should be different. That is compliance, not inconsistency.")
    add("5.1", "Open actions", "h-governance-actions", "A",
        "Governance meetings produce actions and nobody tracks whether they close. The same action appears for a year. What tracking is missing?",
        "An action log with owners and dates", "A longer meeting", "More actions", "A ban on actions",
        "An untracked action will be read aloud forever. The log is what makes it close.")
    add("5.2", "Risk taxonomy use", "h-use-categories", "B",
        "Risks are not categorized, so you cannot see that most of them are vendor risks. What would the categories reveal?",
        "Nothing", "Concentration in one cause, which a flat list hides", "The font", "The appetite automatically",
        "Categories show piles. A flat list hides that vendors are the pile.")
    add("5.5", "Report timing", "h-draft-to-management", "D",
        "Management sees the audit findings for the first time in the final board pack and is surprised. What earlier step was skipped?",
        "Surprising the board", "Hiding the draft", "A rule that management must not see findings", "A draft discussion so facts can be corrected before the board",
        "Surprises are how facts get argued in the wrong room. The draft is where facts are checked.")
    add("5.6", "Numbers offline test", "h-test-offline-list", "C",
        "You claim clerks have an offline list of vendor numbers. In a drill the list cannot be found. What did the drill show?",
        "The list works", "Drills are unnecessary", "The claimed list is not actually available", "Mail is a fine substitute",
        "The drill is the test of the claim. Not found means the control is not there.")
    add("5.3", "Materiality", "h-what-is-material", "A",
        "The contract says the vendor will notify you of material security changes and does not define material. They do not tell you about a change you would have called material. What clause is weak?",
        "The definition of material", "A clause that is perfectly clear", "A clause that lists every IP address", "A clause that forbids notice",
        "Undefined material means they decide. Define the changes that matter.")
    add("5.4", "Access request identity", "h-agent-letter", "B",
        "An access request arrives with a signed authority from the subject, and your process has no step for authorities, so you drop it. What step is missing?",
        "A step that drops every request", "A step that checks an authority and then responds", "A step that publishes the data", "A step that asks the subject to waive the right",
        "Authorities are a normal path. Dropping them because the form has no box is your gap.")
    add("5.1", "Speak-up retaliation check", "h-check-retaliation", "D",
        "After a report, the reporter's ratings drop and their manager says it is unrelated. What should HR and security examine?",
        "Nothing. Ratings are unrelated by definition", "The reporter's next report, to punish it", "How to hide the rating change", "Whether the rating drop is retaliation for the report",
        "A sudden rating drop after a report is the pattern retaliation makes. Someone has to look.")
    add("5.2", "Treatment cost", "h-cost-of-delay", "A",
        "Delaying a treatment saves this quarter's budget and leaves an out-of-appetite risk in place. What cost is the budget save ignoring?",
        "The expected loss of carrying the risk for the delay", "Nothing. Delay is free", "The logo", "A requirement that out-of-appetite risks are cheap",
        "The save is real and so is the expected loss. The decision has to show both.")
    add("5.5", "Population of vendors", "h-audit-vendor-list", "C",
        "An audit of vendor assessments uses a list the security team typed. Accounts payable has more vendors who receive data. Which list should define the population?",
        "The typed list, because it is tidy", "The shortest list", "The list of vendors who actually receive data", "The list of vendors the team likes",
        "The population is the risk, not the tidy list. Who receives data is the population.")
    add("5.6", "Drill the number source", "h-drill-directory", "B",
        "Clerks are told to use the vendor master file for callbacks and in a drill they use the email instead because the master file is slow to open. What does the drill prove?",
        "The master file is fast enough",
        "The right number loses when it is slower than the email. Speed is part of the control",
        "Drills are invalid if anyone is busy",
        "Email numbers are safer because they are newer",
        "Under pressure people take the fast path. The right number has to be the fast one.")

    for item in pool_d5_projects.PROJECTS:
        P(*item)
