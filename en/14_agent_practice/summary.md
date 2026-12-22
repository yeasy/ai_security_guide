## Chapter Summary

**Mechanisms outside the model must check the actions it proposes, and only complete tasks and attack chains can show whether the design works.**

- **Case study** ([14.1](14.1_case_study.md)): Check read access and disclosure authorization separately, and bind approval to specific arguments. After the redesign, retest with the same attacks and record the residual risks.
- **Security overview** ([14.2](14.2_security_panorama.md)): Separate reading from planning, maintain argument provenance in code, keep credentials outside the sandbox, and let code decide whether the loop continues.
- **Coding agents** ([14.3](14.3_coding_agents.md)): Every file in a repository may carry an injection, and the code the agent produces gets executed. Skip confirmation only with sandboxing and credential isolation in place, and determine whether tests pass in an environment the agent cannot modify.
- **Business scenarios** ([14.4](14.4_scenario_playbooks.md)): The first rollout phase relies mainly on gates outside the model. Guardrails and injection detection come later. Deterministic tests must all pass, while attack success rates only establish frequency.
- **Payments** ([14.5](14.5_payment_security.md)): Signed mandates or restricted tokens limit individual authorizations. Cumulative budgets need atomic reservations in a trusted ledger, and a timeout does not mean that no payment was made.
- **Covert sabotage and misalignment** ([14.6](14.6_sabotage_ai_control.md), [14.7](14.7_agentic_misalignment.md)): Reviewing outputs alone may miss an extra action taken in secret. Monitoring and system prompts only reduce frequency. Permissions, tiered controls on irreversible actions, and environment isolation limit the consequences.

Revalidate after any change to models, tools, skills, or permission settings.

### Review and Exercises

1. Choose an attack chain from the email and document assistant. List the components it traverses, the points where it can be blocked, and the residual risks. Use the checklist in [14.2](14.2_security_panorama.md) to identify any missing controls.
2. Choose a coding agent or one of the business scenarios in [14.4](14.4_scenario_playbooks.md). Specify the required controls, execution path, and acceptance test cases. If the scenario involves payments, also check whether authorization binds the actual transaction parameters and whether execution can continue after the budget changes.
3. Choose a synthetic scenario in which the agent completes the primary task but secretly takes an extra action. Explain what a single output review would miss and which execution records could reveal the extra action. Compare the scenario with the misalignment stress tests in [14.7](14.7_agentic_misalignment.md) and identify the assumptions each evaluation tests.
4. Choose an agent you know well. Suppose its model, one tool, or one skill is replaced. For each change, list the test cases to rerun and the security assumptions to confirm again.
