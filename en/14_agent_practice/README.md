# Chapter 14 Agent Security in Practice

Security designs have to be verified across complete tasks. Can repository content turn into commands? Can the model bypass oversight? Is authorization bound to the arguments actually used at execution time? Does a failure leave records that can be verified? This chapter examines these questions using specific systems and test scenarios.

## Learning Objectives

After reading this chapter, you should be able to:

1. Separate capabilities and design data flow policies for an email and document assistant, retest the design against each attack chain, and list the residual risks and costs.
2. Trace a request through the twelve steps and identify which component is responsible for policy checks, human confirmation, credential attachment, and stop decisions.
3. Decide when a coding agent may skip confirmation and who should determine whether tests pass.
4. Choose the mandatory Phase 1 controls for a business scenario, and distinguish deterministic tests that must all pass from attack success rates, which only establish frequency.
5. Explain what payment mandates can prove and why cumulative budgets still need a trusted ledger.
6. Explain what system prompts and monitoring of model reasoning each cannot guarantee.

## Reading Path

**Start with a complete case study.** [14.1](14.1_case_study.md) starts with a basic email and document assistant, then walks through threat modeling, control design, and retesting against the same attacks. [14.2](14.2_security_panorama.md) distills the case into a runtime sequence, component responsibilities, and a review checklist.

**Apply the design to business scenarios.** [14.3](14.3_coding_agents.md) examines repository, command execution, and continuous integration boundaries for coding agents. [14.4](14.4_scenario_playbooks.md) applies the controls to other scenarios. [14.5](14.5_payment_security.md) takes a closer look at whether payment execution matches the authorization.

**Finally, examine threats from the model itself.** [14.6](14.6_sabotage_ai_control.md) uses covert sabotage evaluations to test oversight and control protocols. [14.7](14.7_agentic_misalignment.md) uses misalignment stress tests to examine how models behave when their authorized objectives come under pressure, then revisits the boundaries designed earlier in the chapter.
