## Chapter Summary

**Every applicable requirement needs an owner, controls, and evidence that others can review. Treat any item without evidence as unmet.**

- Regulatory obligations depend on jurisdiction, role, system type, and dates of application. The system’s name or deployment location alone cannot settle them ([Section 15.1](15.1_regulations.md)).
- Responsible AI principles can be checked only when each has an owner, an assessment method, and a response for falling short. The safety frameworks of frontier labs are voluntary commitments, not legal obligations ([Section 15.2](15.2_responsible_ai.md)).
- Maturity rests on processes and deliverables, and no benchmark score can stand in for them. The levels and thresholds in [Section 15.3](15.3_maturity_model.md) are this book’s examples.
- Passing other items does not offset missing evidence for one. Reassess earlier conclusions after changing models or expanding permissions or data scope. Statutory deadlines for reporting security incidents can be as short as a few hours ([Section 15.4](15.4_compliance_operational.md)).
- The model, harness, tools, and environment together determine an agent’s behavior. Deterministic code and environment permissions form the boundary, and guard models only supplement it ([Section 15.5](15.5_trustworthy_agents.md) and [Section 15.6](15.6_emerging_threats.md)).
- Fixed test sets, single evaluation scores, and checks on individual pieces of content can all lead to false conclusions about security ([Section 15.6](15.6_emerging_threats.md)).
- AI can now write complete exploit chains, and the bottleneck in defense is shifting to validation, disclosure, and remediation. Before adopting a new technology, establish the conditions under which its guarantees hold and what happens when it fails ([Section 15.7](15.7_future.md)).

### Review and Exercises

1. For a system awaiting deployment, create a table with columns for applicable requirements, owners, engineering controls, and acceptance evidence. Flag any conditions of applicability that remain unconfirmed.
2. Use [Section 15.3](15.3_maturity_model.md) to select the current maturity level and provide existing evidence for each criterion. Then use [Section 15.4](15.4_compliance_operational.md) to assign owners and schedule remediation and review for each gap. If the system includes agents, use [Section 15.5](15.5_trustworthy_agents.md) to check deployment readiness.
3. Choose an emerging threat. Explain which existing assumption it changes, what additional tests it requires, and which risks remain under the control of existing permission boundaries. Then choose a future technology direction and list the verification evidence needed before incorporating it into the governance plan.
