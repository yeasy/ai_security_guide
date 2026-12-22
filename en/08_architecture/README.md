# Chapter 8 Security Architecture Design

Security architecture defines how data moves through a system, what each component may do, and which restrictions survive a control failure. Detection always misses some attacks, and input can mislead a model. Permissions, sandboxes, or approvals outside the model must therefore limit any action with consequences. Development, data protection, and the supply chain need the same thing: boundaries that can be checked.

## Learning Objectives

After reading this chapter, you should be able to:

1. List defenses for common attack categories and tell probabilistic detection from deterministic limits.
2. Judge when an application needs only input and output checks and when it requires an agent design that separates control flow from data flow.
3. Decide from reversibility and scope of impact whether an agent action runs automatically, passes a check first, or goes to a human for confirmation.
4. Explain what differential privacy, confidential computing, signatures, and provenance each do and do not guarantee.

## Reading Guide

Use [8.1](8.1_defense_depth.md) and [8.2](8.2_architecture_patterns.md) to identify defenses and architectural patterns. [8.3](8.3_access_control.md) translates them into permissions for resources and actions. The design must also cover the delivery process ([8.4](8.4_security_sdlc.md)), data protection ([8.5](8.5_privacy_enhancing.md)), and the provenance of models, dependencies, and services ([8.6](8.6_supply_chain.md)).
