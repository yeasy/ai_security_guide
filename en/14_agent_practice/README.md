# Chapter 14 Agent Security in Practice

Test security controls across complete tasks. How does repository content influence commands? Can the model bypass oversight? Can authorization be bound to the arguments actually used at execution time? Does a failure leave records that can be verified? This chapter examines these questions using specific systems and test scenarios.

## Learning Objectives

After reading this chapter, you should be able to:

1. Model threats, separate capabilities, and design data flow policies for an email and document assistant. Test the design against attack chains and document residual risks and costs.
2. Trace a request through policy checks, human confirmation, credential attachment, and stop conditions. Use a comprehensive security checklist to review each component’s responsibilities.
3. Explain why coding agents have all three properties by default and describe how to harden repository content, configuration files, generated code, distribution channels, and continuous integration.
4. Select required controls, tool combinations, rollout sequences, and acceptance tests for scenarios involving RAG knowledge assistants, customer support, browsers, MCP services, and multi-agent systems.
5. Check that payment authorization binds to the actual execution arguments and verify execution limits as budgets and system state change.
6. Distinguish the questions that covert sabotage and misalignment evaluations address. Explain which guarantees system prompts and monitoring of model reasoning cannot provide on their own.

## Reading Path

**Start with a complete case study.** [14.1](14.1_case_study.md) starts with a basic email and document assistant, then walks through threat modeling, control design, and retesting against the same attacks. [14.2](14.2_security_panorama.md) distills the case into a runtime sequence, component responsibilities, and a review checklist.

**Apply the design to business scenarios.** [14.3](14.3_coding_agents.md) examines repository, command execution, and continuous integration boundaries for coding agents. [14.4](14.4_scenario_playbooks.md) applies the controls to other scenarios. [14.5](14.5_payment_security.md) takes a closer look at whether payment execution matches the authorization.

**Finally, examine threats from the model itself.** [14.6](14.6_sabotage_ai_control.md) uses covert sabotage evaluations to test oversight and control protocols. [14.7](14.7_agentic_misalignment.md) uses misalignment stress tests to examine how models behave when their authorized objectives come under pressure, then revisits the boundaries designed earlier in the chapter.
