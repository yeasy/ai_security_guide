## Chapter Summary

Governance translates requirements into responsibilities and verifiable evidence. First, identify the applicable jurisdictions, organizational roles, and system classification. Then map obligations to data handling, permissions, evaluations, incident response, and audit deliverables. See [Section 15.1](15.1_regulations.md) and [Section 15.4](15.4_compliance_operational.md) for specific timelines and conditions.

A maturity assessment requires evidence of how teams work and what they deliver. A benchmark score alone cannot establish that. Deploying an agent also requires assessing the model, runtime, tools, and environment together. Model-based guardrails can only supplement deterministic permission and egress controls.

Use emerging threats and technological developments to update threat models and verification plans. For each new mechanism, specify the conditions under which it applies, the guarantees that can be tested, and the consequences it leaves unaddressed.

### Review and Exercises

1. For a system awaiting deployment, create a table with columns for applicable requirements, owners, engineering controls, and acceptance evidence. Flag any conditions of applicability that remain unconfirmed.
2. Use [Section 15.3](15.3_maturity_model.md) to select the current maturity level and provide existing evidence for each criterion. Then use [Section 15.4](15.4_compliance_operational.md) to assign owners and schedule remediation and review for each gap. If the system includes agents, use [Section 15.5](15.5_trustworthy_agents.md) to check deployment readiness.
3. Choose an emerging threat. Explain which existing assumption it changes, what additional tests it requires, and which risks remain under the control of existing permission boundaries. Then choose a future technology direction and list the verification evidence needed before incorporating it into the governance plan.
