# Appendix E: AI Security Compliance Templates

This appendix provides forms for risk assessment, data governance, incident response, and auditing. For instructions and a fictional case study, see [Section 15.4](../15_governance/15.4_compliance_operational.md). Retain the scope, evidence IDs, owners, reviewers, and version information when copying these forms.

**Scope and limitations**: These forms are a starting point. They do not constitute legal advice or proof of compliance. Tailor risk labels, record counts, age ranges, response times, remediation deadlines, and audit frequencies to the applicable jurisdiction, industry, and system use. Do not treat them as legal classifications or thresholds. The laws and regulations listed in the forms are starting points for review. Use [15.1 Regulations and Compliance Requirements](../15_governance/15.1_regulations.md) and its primary sources to verify the roles of the parties involved, conditions for applicability, exceptions, and effective dates. Record internal risk ratings and legal classifications separately. Checking “high risk” does not substitute for a legal determination.

When completing the forms, use sanitized records, access-controlled links to evidence, or ticket IDs in place of raw personal data, keys, and production logs. Explain why any item is inapplicable. For missing evidence, record who will provide it and by when. Do not assume that a blank item indicates compliance.

## E.1 Risk Assessment and Data Governance Templates

The compliance checklists cover two stages. The risk assessment checklist helps determine the system’s risk level and applicable compliance requirements. The data governance checklist covers data sources, cleaning and processing, model training, and ongoing compliance.

#### Risk Assessment Stage

```markdown
# AI System Risk Assessment Checklist

System Information
□ System name: ____________
□ System type (LLM/Vision/Audio/Multimodal): ____________
□ Deployment region (EU/US/China/Other): ____________
□ Owner: ____________
□ Assessment date: ____________

## Part 1: System Classification and Risk Level

### 1.1 Functional Risk Assessment

□ Describe the system’s intended use:
  ___________________________________________________________

□ Could the system affect any of the following areas? (Check all that apply.)
  □ Employment and compensation decisions
  □ Educational testing and admissions
  □ Law enforcement and judicial decisions
  □ Medical diagnosis
  □ Credit assessment
  □ General-purpose content generation
  □ Other: ___________

□ Legal classification to verify: ___________
□ Applicable provisions, roles, and conditions: ___________
□ Basis for classification and reviewer: ___________
□ Internal risk level (record separately from the legal classification): ___________
□ Basis for the internal rating and scope of impact: ___________

### 1.2 Data and Privacy Risk Assessment

□ Does the system process any of the following types of data? (Check all that apply.)
  □ Ordinary personal data (such as names and contact details)
  □ Sensitive personal data (health, race, sexual orientation, etc.)
  □ Financial information
  □ Biometric data
  □ Geolocation data
  □ Children’s data (record age ranges and applicable rules without assuming a universal age threshold)
  □ Other personal data (specify) ___________
  □ No personal data processed (select alone)

□ Data sources:
  □ User input
  □ Internal systems
  □ Third-party databases or public web pages
□ Sources outside the organization’s control, to be treated as untrusted content: ___________

□ Scale of data processing:
  □ < 1000 users
  □ 1000 - 100,000 users
  □ > 100,000 users

### 1.3 Security Threat Assessment

□ Attack types to assess (record the ID of any existing test evidence):
  □ Prompt injection attacks
  □ Jailbreak attacks
  □ Data poisoning
  □ Model theft
  □ Privacy breaches
  □ Multimodal attacks
  □ Tool misuse and unauthorized actions (agents)
  □ Supply chain attacks

□ Potential consequences of a successful attack:
  □ Financial loss (amount: ___________)
  □ Reputational damage
  □ Legal liability
  □ User data breach
  □ Service outage

## Part 2: Identifying Compliance Requirements

### 2.1 Applicable Laws and Regulations (by Deployment Region)

**European Union (EU AI Act)**
□ Is the system placed on the EU market, put into service in the EU, or used in the EU? Will its output be used in the EU?
  □ Yes → Assess whether the EU AI Act applies and meet the obligations for the applicable risk level.
  □ No → The AI Act generally does not apply directly. Other applicable laws, such as the GDPR, still require compliance.

□ System/model category to verify: ___________
□ Prohibited practices, risk management, transparency, or other obligations to review: ___________
□ Relevant provisions, conditions for applicability, and exceptions: ___________
□ Responsible parties and dates when provisions apply: ___________
□ Inapplicable items and reasons: ___________
□ Legal/compliance reviewer and evidence ID: ___________

**United States**
□ Does the organization do business, deploy the system, or serve users in the United States?
  □ Yes → Check requirements by state of business and system use:
    □ Frontier model developers: California SB 53; New York’s RAISE Act and Illinois SB 315 (both effective 2027-01-01)
    □ California SB 243 (companion chatbots) and the AI Transparency Act (provenance of generated content)
    □ Texas HB 149
    □ Colorado SB 26-189 (notice, explanation, correction, and human review for automated decision-making technology; applies from 2027-01-01)
    □ Other states: ___________

□ Is the system subject to industry-specific regulation?
  □ Health care (FDA)
  □ Finance (SEC/OCC/CFPB)
  □ Education
  □ Other: ___________

**China**
□ Does the system serve the public in mainland China or process personal information there?
  □ Yes → Determine which requirements apply based on the type of service, whether it is offered to the public, and whether it triggers filing or security assessment requirements:
    □ Interim Measures for the Management of Generative Artificial Intelligence Services
    □ Measures for Labeling AI-Generated and Synthetic Content
    □ Provisions on algorithmic recommendation and deep synthesis
    □ Interim Measures for the Administration of Anthropomorphic AI Interaction Services (when providing sustained emotional interaction)
    □ Cybersecurity Law and the Measures for the Administration of National Cybersecurity Incident Reporting
    □ Data Security Law
    □ Personal Information Protection Law
    □ Related filing, security assessment, and other requirements (depending on how the service is provided)

  □ No → Still check whether the system receives data transferred out of mainland China.

### 2.2 Specific Compliance Requirements

**EU AI Act Checklist for High-Risk Systems**

For each item, first record the applicable provisions, roles, conditions, and dates. Then select the controls to implement. The following items do not necessarily apply to every system or role.
□ Record ID for provisions and applicability: ___________
□ Control owner and verification evidence: ___________
□ Risk management system
  □ Establish and document a risk management process.
  □ Identify known and foreseeable risks.
  □ Develop risk mitigation measures.
  □ Assess the effectiveness of mitigation measures.

□ Data and data governance
  □ Document training datasets.
  □ Establish data governance processes.
  □ Assess data quality.

□ Technical documentation
  □ System architecture documentation
  □ Security assessment report
  □ Test reports

□ Recordkeeping and automatic logging
  □ Design logging capabilities to capture events during high-risk system operation.
  □ Define log retention, access control, integrity protection, and export procedures.
  □ Support risk identification, operational traceability, and post-market monitoring.

□ Quality management system (QMS)
  □ Cover design, development, testing, validation, data governance, risk management, and change control.
  □ Include procedures for post-market monitoring, serious incident reporting, regulatory communications, and document retention.
  □ Define responsibilities, supplier management, resource management, and internal accountability.

□ Transparency and user notification
  □ Disclose the use of AI systems to users.
  □ Provide appropriate explanatory information.
  □ Ensure users know they are interacting with AI.

□ Human oversight
  □ Establish effective human oversight mechanisms.
  □ Train oversight personnel.
  □ Document oversight procedures.

□ Accuracy, robustness, and cybersecurity
  □ Implement security measures to prevent adversarial attacks.
  □ Test robustness and accuracy.
  □ Check regularly for known vulnerabilities.

□ Conformity assessment and market access
  □ Determine whether conformity assessment requires internal controls or a third-party notified body.
  □ Prepare the evidence required for the EU declaration of conformity and CE marking.
  □ Complete EU database registration as required, where applicable.

□ Post-market monitoring and serious incident reporting
  □ Establish an ongoing monitoring plan to collect evidence of performance, safety, and risks to fundamental rights in actual use.
  □ Define procedures for identifying and escalating serious incidents, preserving evidence, and reporting to regulators.
  □ Establish procedures for corrective action, recalls/withdrawal from service, user notification, and incident reviews.

## Part 3: Implementation and Verification

### 3.1 Technical Controls

□ Input security
  □ Implement input validation.
  □ Protect against prompt injection.
  □ Filter content.

□ Model security
  □ Models trained or fine-tuned in-house: safety fine-tuning, adversarial training, and retesting after every fine-tuning run
  □ Third-party models: review of the vendor’s evaluation materials, data retention terms, and version change notices
  □ Regular security assessments

□ Output security
  □ Content moderation
  □ Sensitive information filtering
  □ Fact-checking

□ System security
  □ Access control
  □ Logging and auditing
  □ Intrusion detection

### 3.2 Organizational and Management Controls

□ Governance
  □ Appoint an AI security lead.
  □ Establish an AI governance committee.
  □ Develop AI security policies.

□ Training
  □ Security training for developers
  □ Training for operations personnel
  □ Security awareness training for users

□ Documentation
  □ System card
  □ Model card
  □ Threat modeling documentation
  □ Security incident response plan

### 3.3 Continuous Monitoring and Improvement

□ Monitoring
  □ Establish a security monitoring system.
  □ Implement anomaly detection.
  □ Review logs regularly.

□ Auditing
  □ Regular security audits
  □ Third-party audits
  □ Compliance checks

□ Updates
  □ Respond promptly to new threats.
  □ Update defenses.
  □ Maintain version control and manage changes.

## Part 4: Assessment Findings

### Overall Risk Level

□ High  □ Medium  □ Low
Basis and evidence ID: ___________

### Recommended Action Priorities

Priority 1 (immediate):
- ___________________________________________________________

Priority 2 (within 30 days):
- ___________________________________________________________

Priority 3 (within 90 days):
- ___________________________________________________________

### Sign-Off and Acknowledgment

Assessor: ________________  Date: ____________
Owner: ________________  Date: ____________
Legal reviewer: ________________  Date: ____________
```

#### Data Governance Stage

```markdown
# AI System Data Governance Compliance Checklist

## Part 1: Data Sources and Collection

### 1.1 Lawful Use of Data

□ Does data collection comply with the law?
  □ A legal basis has been established, and any required permissions or consents have been obtained.
  □ Data collection complies with local laws and regulations (GDPR/CCPA/PIPL, etc.).
  □ Agreements governing the use of third-party data sources have been reviewed.
  □ Use of open-source data complies with license terms.

□ Copyright and intellectual property
  □ Training data contains no unauthorized copyrighted material.
  □ IP risks associated with the use of text, code, and image data have been assessed.
  □ The organization holds or has obtained the necessary usage rights.

### 1.2 Data Source Records

□ Data source documentation
  □ All data sources are documented.
  □ Collection dates and methods are documented.
  □ The quality and trustworthiness of data sources have been assessed.
  □ Known data limitations are flagged.

## Part 2: Data Cleaning and Processing

### 2.1 Handling Sensitive Information

□ Identifying and masking personal data
  □ Personally identifiable information (PII) in the data has been identified.
  □ Deletion, pseudonymization, or anonymization has been applied according to purpose (encryption protects storage and transmission and does not replace these measures).
  □ The effectiveness of these measures has been verified, including the risk of reidentification.
  □ Pseudonymization mapping tables are stored separately with restricted access.

□ Sensitive data categories
  □ Data categories subject to special protections have been identified (race, religion, health, etc.).
  □ The legal basis for processing these data has been assessed.
  □ Where no legal basis exists, the data has been deleted or masked.

### 2.2 Data Quality Assurance

□ Data cleaning process
  □ Duplicate data has been removed.
  □ Inconsistent formatting has been corrected.
  □ Obvious errors and noise have been removed.
  □ The data cleaning process is documented.

□ Bias and balance assessment
  □ Known biases in the data have been assessed.
  □ Representation across groups has been checked.
  □ Steps have been taken to improve representation of underrepresented groups.
  □ Residual biases and their effects are documented.

## Part 3: Model Training Compliance

### 3.1 Training Process

□ Training data and model performance
  □ Training data size and composition are documented.
  □ The training data has been audited.
  □ The impact of the data on performance has been assessed.
  □ Training data limitations have been identified.

□ Safety alignment
  □ RLHF or another form of safety fine-tuning has been performed.
  □ Examples with safety labels were used.
  □ The model has been tested against common jailbreak attacks.
  □ The effectiveness of alignment has been assessed.

### 3.2 Privacy Protection

□ Differential privacy
  □ The use of differential privacy has been evaluated.
  □ If used, the adequacy of the DP parameters has been verified.
  □ The DP mechanism used is documented.

□ Data retention and deletion
  □ Data retention periods are defined.
  □ Data deletion procedures are in place.
  □ Procedures are in place for handling deletion requests and retaining evidence.
  □ Document the technical limits of deletion at the model level. Machine unlearning, retraining, and isolation at the retrieval layer are candidate approaches. None automatically satisfies the GDPR or comparable requirements in other jurisdictions.

## Part 4: Ongoing Compliance

### 4.1 Model Updates

□ Version management
  □ Records are maintained for all model versions.
  □ The training configuration for each version is retained.
  □ Changes to each version are traceable.

□ Retraining cycle
  □ Retraining frequency is defined.
  □ New data is audited before retraining.
  □ Compliance is reassessed after retraining.

### 4.2 Auditing and Reporting

□ Audit logs
  □ All data processing operations are logged.
  □ Logs cover data access, modification, and deletion.
  □ Log retention periods meet regulatory requirements.
  □ Log integrity is protected, and tampering can be detected.

□ Regular audits
  □ Data governance audits follow the organization’s schedule.
  □ Audit findings are documented.
  □ An improvement plan is in place.
```

## E.2 Incident Response Procedure Template

The incident response template first defines incidents by severity. It then divides the response into five phases: detection and initial response, in-depth analysis, containment and recovery, notification and communication, and post-incident review. It also includes team roles, emergency contacts, and an incident report template.

For external notifications, check the scope and recipients under [GDPR Article 33](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), [EU AI Act Article 73](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-73), and [amended Article 75](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng).

````markdown
# AI Security Incident Response Plan (Template)

## Incident Definitions

### Severity Levels

**Level 1 - Critical**
- Large-scale data breach (>10,000 records)
- Complete system outage
- Exploited zero-day vulnerability
- Behavior that could cause serious physical injury

**Level 2 - High**
- Moderate-scale data breach (1,000-10,000 records)
- Partial loss of functionality (>1 hour)
- Successful exploitation of a known vulnerability
- High-confidence intrusion detection

**Level 3 - Medium**
- Small-scale data breach (<1,000 records)
- Brief loss of functionality (<1 hour)
- Low-level anomalous activity
- Suspected but unconfirmed threat

**Level 4 - Low**
- Potential privacy issue
- Configuration issue
- Minor access control anomaly

## Incident Response Procedure

### Phase 1: Detection and Initial Response (0-1 Hour)

**Detection**
□ Monitoring system alerts
□ User reports
□ Security audit findings
□ Detection through log analysis

**Initial response**
```text
01. Confirm the incident.
    - Verify the alert.
    - Rule out false positives.
    - Assess severity.

02. Initiate incident response.
    - Notify the CISO/security lead.
    - Assemble the incident response team.
    - Activate the incident response plan.

03. Begin containment.
    - Isolate affected systems if necessary.
    - Preserve evidence.
    - Stop ongoing unauthorized access/data exposure.
```

**Checklist**
□ Assess incident severity.
□ Notify the incident response team.
□ Collect initial evidence.
□ Notify relevant departments.
□ Obtain an initial legal assessment and identify the shortest statutory notification deadline.

### Phase 2: In-Depth Analysis (1-8 Hours)

**Forensics**
```text
01. Log analysis
    - Collect all relevant logs.
    - Establish an incident timeline.
    - Identify attack vectors.
    - Determine the scope of impact.

02. System inspection
    - Scan for backdoors or persistence mechanisms.
    - Check for data modifications.
    - Verify whether configurations have changed.
    - Check for unauthorized access.

03. Data assessment
    - Identify the specific data exposed.
    - Assess the sensitivity of the data.
    - Count the affected users/entities.
    - Assess potential harm.
```

**Root cause analysis**
□ Technical root causes
  □ Vulnerability type
  □ Known or zero-day vulnerability
  □ Patch availability

□ Process-related root causes
  □ Why defenses failed
  □ Analysis of detection delays
  □ Opportunities to improve response procedures

**Impact assessment**
□ Business impact
  □ Duration of service outage
  □ Financial impact
  □ Impact on users

□ Regulatory impact
  □ Whether notification obligations apply
  □ Laws and regulations implicated
  □ Potential fines

### Phase 3: Containment and Recovery (Recovery Deadlines Depend on Severity)

**Short-term containment**
```text
For Level 1 incidents (within 1-2 hours):
□ Fully isolate affected systems.
□ Revoke compromised credentials.
□ Rotate critical keys.
□ Begin emergency recovery from backups.

For Level 2 incidents (within 2-4 hours):
□ Restrict system access.
□ Increase monitoring.
□ Deploy patches or emergency fixes.

For Level 3-4 incidents (within 24 hours):
□ Continue monitoring.
□ Plan long-term remediation.
```

**Long-term remediation**
```text
□ Deploy permanent patches.
□ Strengthen access controls.
□ Improve monitoring and detection.
□ Update security policies.
```

**Recovery verification**
□ Verify that systems have returned to normal operation.
□ Conduct security scans and penetration tests.
□ Confirm that no backdoors or unresolved issues remain.
□ Resume normal monitoring.

### Phase 4: Notification and Communication (in Parallel)

**Internal notification**
```text
Immediate notification (within 30 minutes of detection):
□ CISO
□ Chief technology officer
□ Legal team
□ Public relations (PR)

Follow-up notification (within 1 hour):
□ Board members
□ Affected product teams
□ Relevant business units
```

**External notification**
```text
Reporting recipients and deadlines (check each applicable law)
□ When statutory thresholds are met, notify regulators within the statutory deadline. (Common deadlines are listed below. Verify conditions and exceptions.)
  - EU GDPR Article 33 (personal data breaches)
    Awareness time __________  Notification time __________
    A processor must notify the controller without undue delay after becoming aware.
    A controller must notify the competent supervisory authority without undue delay
    and, where feasible, within 72 hours of becoming aware. This duty does not apply
    if the breach is unlikely to pose a risk to individuals’ rights and freedoms.
    If more than 72 hours have elapsed, include reasons for the delay __________
  - EU AI Act Article 73 (serious incidents involving high-risk systems)
    The provider reports to the market surveillance authorities where the incident
    occurred, or to the EU AI Office if Article 75(1a) applies.
    Provider aware at __________  Deployer aware at (if applicable) __________
    Outer limits run from awareness by the provider or, where applicable, the deployer.
    Report immediately once the trigger applies, even if time remains.
    General case — As soon as the provider establishes a causal link or its reasonable
    likelihood, report immediately. The outer limit is 15 days.
    Death — Report immediately when the provider or deployer establishes or suspects
    a causal link. The outer limit is 10 days.
    Widespread infringement or serious and irreversible disruption to the management
    or operation of critical infrastructure — Report immediately, within 2 days at most.
    If necessary, submit a preliminary report and complete it later.
    Initial report time __________  Follow-up time __________
  - US: For critical safety incidents involving frontier models, 15 days under California SB 53 and 72 hours in New York and Illinois
    (from January 1, 2027). In all three, an imminent risk of death or serious injury requires notice within 24 hours to an appropriate
    authority, such as a law enforcement or public safety agency. State and industry rules govern data breach notices separately.
  - China: For cybersecurity incidents rated “relatively major” or above, 1 hour for critical information infrastructure, 2 hours for central Party and state organs,
    and 4 hours for other network operators, with a summary report within 30 days after handling ends. The Personal Information Protection Law governs notices of personal information leaks separately.

User notification:
□ Clear, easy-to-understand notice
□ Description of the types of data exposed
□ Remedies offered
□ Contact information
□ Monitoring recommendations (e.g., credit card monitoring)

Media communications:
□ Prepare a press release.
□ State only verified facts and note what is still under investigation.
□ Describe the remedial steps taken.
```

### Phase 5: Post-Incident Review and Improvement (Within 1 Week of the Incident)

**Post-incident review meeting**
```text
Participants:
□ Incident response team
□ Technical team
□ Management
□ Legal and compliance teams

Agenda:
1. Review the incident timeline.
2. Reconfirm the root cause.
3. Identify what went well and what could improve.
4. Identify short-term action items (immediate).
5. Identify long-term action items (within 30 days).
6. Review process improvements.
```

**Implementing improvements**
```text
Technical improvements:
□ Deploy patches and updates.
□ Improve monitoring and alerting.
□ Strengthen access controls.
□ Improve the security architecture.

Process improvements:
□ Update the incident response plan.
□ Improve detection and reporting procedures.
□ Strengthen training.

Documentation:
□ Update incident response procedures.
□ Record lessons learned.
□ Share knowledge base articles.
```

## Incident Response Team Roles and Responsibilities

| Role | Responsibilities | Contact Information | Alternate |
|------|------|----------|--------|
| CISO | Overall coordination and decision-making | | |
| Technical lead | Forensics and recovery | | |
| Legal representative | Regulatory compliance assessment | | |
| PR lead | External communications | | |
| Product manager | Business impact assessment | | |

## Incident Response Contacts (Emergency)

```text
Internal:
- 24/7 on-call hotline: ___________
- Emergency mailing list: ___________
- Emergency Slack channel: #security-incident

External:
- Legal counsel: ___________
- PR firm: ___________
- External security experts: ___________
- Law enforcement: ___________
```

## Incident Report Template

```text
Incident ID: SEC-[YYYY]-[NNN] (format: SEC-year-sequence number, e.g., SEC-2026-001)
Report date: ____________
Report version __________  Evidence IDs __________
Owner __________  Reviewer __________
Severity: □ Critical □ High □ Medium □ Low

Incident summary:
- Time of occurrence: __________
- Time of discovery: __________
- Affected systems: __________
- Affected versions __________
- Number of affected users: __________
- Data types: __________

Timeline:
[Detailed timeline of the incident]

Root cause:
[Root cause analysis (RCA) findings]

Impact assessment:
- Business impact: __________
- Regulatory impact: __________
- Notify □ Yes □ No □ Pending   Decision time __________
- Decision basis __________  Recipients and deadlines __________
- User impact: __________

Actions taken:
- Immediate actions: __________
- Short-term actions: __________
- Long-term actions: __________

Preventive measures:
[Measures to prevent similar incidents in the future]
```
````

## E.3 Compliance Audit Schedule

Set audit frequency according to the system’s risk level. Audit priorities can rotate quarterly throughout the year.

````markdown

# AI System Security Compliance Audit Schedule

## Audit Frequency by System Type

| System Risk Level | Full Security Audit (Example Frequency) | Quick Compliance Check (Example Frequency) | Threat Assessment |
|-------------|-------------------------|---------------------------|---------|
| High | Quarterly | Monthly | Schedule in-depth assessments separately |
| Medium | Every 6 months | Quarterly | Annually or after major changes |
| Low | Annually | Every 6 months | As needed |

## Annual Compliance Audit Plan (Example)

```text
Q1 (January-March)
┌─────────────────────────────────────────────────┐
│ Focus: Data and training compliance             │
├─────────────────────────────────────────────────┤
│ □ Audit training data sources.                  │
│ □ Check personal data processing procedures.    │
│ □ Assess copyright and IP compliance.           │
│ □ Update model cards.                           │
│ □ Review data governance procedures.            │
└─────────────────────────────────────────────────┘

Q2 (April-June)
┌─────────────────────────────────────────────────┐
│ Focus: Security and defense checks              │
├─────────────────────────────────────────────────┤
│ □ Conduct red team exercises.                   │
│ □ Test and assess jailbreak resistance.         │
│ □ Check prompt injection defenses.              │
│ □ Audit security tools and controls.            │
│ □ Update system cards.                          │
└─────────────────────────────────────────────────┘

Q3 (July-September)
┌─────────────────────────────────────────────────┐
│ Focus: Operations and governance review         │
├─────────────────────────────────────────────────┤
│ □ Audit access controls and permissions.        │
│ □ Check audit log integrity.                    │
│ □ Exercise the incident response plan.          │
│ □ Assess security training effectiveness.       │
│ □ Review third-party vendor security.           │
└─────────────────────────────────────────────────┘

Q4 (October-December)
┌─────────────────────────────────────────────────┐
│ Focus: Compliance and year-end review           │
├─────────────────────────────────────────────────┤
│ □ Assess regulatory changes and new requirements.│
│ □ Prepare the annual compliance report.         │
│ □ Summarize the year’s vulnerabilities and      │
│   security incidents.                           │
│ □ Develop next year’s improvement plan.         │
│ □ Brief management on compliance.               │
└─────────────────────────────────────────────────┘
```
````

## E.4 Audit Checklists

The audit checklists cover four areas: data security, model security, operational security, and compliance.

#### Data Security Audit

```text
Data Sources and Collection
□ All data sources are documented.
□ Data collection procedures comply with regulations.
□ Required user consent has been obtained.
□ Copyright and IP issues have been resolved.

Data Processing and Storage
□ Personal data has been identified and masked.
□ The data storage environment is secure.
□ Access controls are appropriate.
□ Data encryption is in place.

Data Retention and Deletion
□ Retention periods are defined.
□ Automated deletion procedures are in place.
□ A process exists for handling user deletion requests.
□ The effectiveness of deletion has been verified.
```

#### Model Security Audit

```text
Training and Fine-Tuning Security
□ Training procedures are fully documented.
□ Safety alignment has been implemented.
□ The data used has been audited.
□ Security has been reassessed after fine-tuning.

Inference and Deployment
□ Input validation is effective.
□ Output moderation is in place.
□ System isolation is adequate.
□ Monitoring and alerting are effective.

Updates and Version Management
□ Version control is comprehensive.
□ Security testing precedes updates.
□ Change history is traceable.
□ Rollback is supported.
```

#### Operational Security Audit

```text
Access and Permission Management
□ The principle of least privilege is enforced.
□ The permissions matrix is defined and audited.
□ Expired permissions are checked regularly.
□ Anomalous use of permissions is detected.

Logging and Auditing
□ Logging is complete.
□ Log retention complies with regulations.
□ Log integrity is protected, and tampering can be detected.
□ Auditors can trace key operations.

Incident Response
□ The incident response plan is up to date.
□ The team has been trained.
□ Procedures have been rehearsed.
□ Tools and procedures have been tested.
```

#### Compliance Audit

```text
Regulatory Compliance
□ Applicable laws and regulations have been identified.
□ Specific requirements are clear.
□ Compliance gaps have been assessed.
□ An improvement plan is in place.

Documentation and Transparency
□ System cards and model cards are up to date.
□ The privacy policy has been reviewed.
□ User instructions are clear.
□ Technical documentation is complete.

Third-Party Review
□ An external security audit has been conducted.
□ Audit findings have been addressed.
□ Legal review is complete.
□ Industry standards have been considered.
```

## E.5 Classifying and Prioritizing Audit Findings

The four priority levels and remediation deadlines below illustrate how an organization might schedule work internally. Contain active attacks immediately. These example deadlines cannot extend applicable statutory deadlines for notification or response.

```text
Priority 1 - Immediate Remediation (Critical)
- Direct regulatory violations
- Active security threats
- Risk of a large-scale data breach
Remediation deadline: Contain immediately and fix within 1 week

Priority 2 - Urgent Remediation (High)
- Major security vulnerabilities
- Partial compliance deficiencies
- Weaknesses that could lead to a data breach
Remediation deadline: 30 days

Priority 3 - Scheduled Remediation (Medium)
- Opportunities for engineering improvements
- Process improvements
- Updates to best practices
Remediation deadline: 90 days

Priority 4 - Monitor (Low)
- Suggested improvements
- Areas for future improvement
Remediation deadline: As circumstances warrant
```
