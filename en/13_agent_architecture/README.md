# Chapter 13 Agent Security Architecture

An agent’s security architecture must limit the harm a mistaken request can cause. Controls include capability separation, data flow restrictions, execution isolation, outbound checks, and delegated authorization. Model-side detection can reduce the frequency of errors, but it cannot replace these execution boundaries.

A tool call begins when the runtime gives the model a task and supporting material. The model returns a tool name and parameters. A policy check consults trusted authorization state and decides whether to deny the call, allow it, or require confirmation. The executor uses the approved parameters to access a restricted resource and returns the result to the runtime. The runtime controls whether the loop continues.

The policy check sits between the model and the executor. Immediately before acting, the executor verifies that the approval still matches the actual parameters. Neither the model nor third-party material can rewrite policy, expand credential scope, or generate a valid approval independently. A sandbox restricts file and network access during execution, and an egress gateway limits where data can go. Together with pre-call checks, these controls form the execution boundary.

## Learning Objectives

After reading this chapter, you should be able to:

1. Apply the Rule of Two to determine whether an agent can read untrusted content, access sensitive resources, and take external actions within a single session. Explain which capability to remove and how to enforce that restriction.
2. Distinguish architectural defenses from probabilistic defenses by asking, “Does the guarantee still hold if an attacker completely controls the model’s output?” Explain the properties guaranteed by dual LLMs, CaMeL, information flow control, and policy-based access control, along with the costs of each approach.
3. Check whether a sandbox isolates both the file system and the network, verify that credentials remain outside the sandbox, and identify execution paths that bypass it.
4. Distinguish among shared service accounts, user impersonation, and explicit delegation. Explain how privileges diminish along a delegation chain and who enforces those limits.
5. Determine whether each category of security tool provides a deterministic guarantee or merely reduces the frequency of adverse events. Check the limits stated in its documentation.
6. Apply the same deterministic policy before tool calls in the OpenAI Agents SDK, Claude Agent SDK, LangGraph, or Google ADK, and bind human confirmation to specific parameters.

## Reading Path

Start with [13.1](13.1_agents_rule_of_two.md) to choose which combinations of capabilities to retain. Then use [13.2](13.2_architectural_defenses.md) to constrain control flow and data flow. Sections [13.3](13.3_sandbox_egress.md) and [13.4](13.4_agent_identity.md) cover how to enforce execution environment and identity boundaries, respectively. Once you have identified the checkpoints, use [13.5](13.5_tooling_selection.md) to select tools and [13.6](13.6_framework_gates.md) to verify framework integration points and pre-execution checks.
