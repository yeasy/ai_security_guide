# Chapter 13 Agent Security Architecture

Once a model has been persuaded to make a bad request, only execution boundaries outside the model can limit the damage. A policy check sits between the model and the executor and consults trusted authorization state to deny a call, allow it, or require confirmation. Immediately before acting, the executor verifies that the approval still matches the actual parameters. A sandbox restricts file and network access during execution, an egress gateway limits where data can go, and delegated authorization limits whose identity is used and which resources it can reach.

Neither the model nor third-party material can rewrite policy, expand credential scope, or generate a valid approval. Model-side detection only reduces the frequency of errors. It cannot replace these boundaries.

## Learning Objectives

After reading this chapter, you should be able to:

1. Determine whether an agent combines untrusted content, sensitive access, and external actions within a single session. Identify which one to remove and the mechanism that enforces its removal.
2. Distinguish architectural from probabilistic defenses by asking whether a constraint still holds when an attacker completely controls the model’s output. Explain what dual LLMs, CaMeL, information flow control, and policy-based access control each guarantee and what each costs.
3. Check whether a sandbox isolates both the file system and the network and whether credentials stay outside it. Identify execution paths that bypass it.
4. Distinguish among shared service accounts, user impersonation, and explicit delegation. Explain how privileges diminish along a delegation chain and who enforces those limits.
5. Apply a deterministic policy before tool calls in an agent framework, bind human confirmation to specific parameters, and identify the gaps in coverage of the tools you choose.

## Reading Path

Start with [13.1](13.1_agents_rule_of_two.md) to choose which combinations of capabilities to retain. Then use [13.2](13.2_architectural_defenses.md) to constrain control flow and data flow. Sections [13.3](13.3_sandbox_egress.md) and [13.4](13.4_agent_identity.md) cover how to enforce execution environment and identity boundaries, respectively. Once you have identified the checkpoints, use [13.5](13.5_tooling_selection.md) to select tools and [13.6](13.6_framework_gates.md) to verify framework integration points and pre-execution checks.
