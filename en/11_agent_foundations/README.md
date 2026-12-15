# Chapter 11 Agent Security Fundamentals

Agents connect models to tools, memory, and the external environment. A single model judgment can trigger a sequence of actions. Security analysis must therefore trace how content influences requests, who authorizes those requests, and whether actions can be reversed or traced if execution fails.

## Learning Objectives

After reading this chapter, you should be able to:

- Explain what the model reads and produces in the agent loop, identify the three points where external content enters the context, and locate where execution actually occurs.
- Distinguish random model errors from manipulation, explain why they have the same consequences and how they differ, and describe why both must pass through the same gate.
- Examine a given agent for untrusted content [A], sensitive access [B], and external actions [C]. Determine whether an attack chain is possible, how strong the gate must be, and which form of defense could apply.
- Use the CAS principle to explain which of generality, autonomy, and security must be sacrificed when choosing any two.
- Plan permission management and audit logging for high-risk actions, including rules for dangerous combinations, levels of human confirmation based on reversibility, and tracing that answers “Which input passage led to which action?”
- Use financial transactions to explain why signing authority should remain independent of the model and identify pre-execution constraints such as amount, recipient, and cumulative limits.

## Reading Path

Start by tracing the agent loop ([11.1](11.1_agent_implementation.md)) to identify the model and the program that executes its requests. Then inventory untrusted sources ([11.2](11.2_threat_model.md)). [Section 11.3](11.3_unreliable_executor.md) establishes who checks actions, [11.4](11.4_lethal_trifecta.md) analyzes combinations of capabilities, and [11.5](11.5_cas_principle.md) formally defines the security trade-offs.

Use common failure modes ([11.6](11.6_typical_failures.md)) to evaluate permission management ([11.7](11.7_permission_governance.md)) and trace design ([11.8](11.8_dark_code.md)). Finally, examine financial transactions ([11.9](11.9_web3_agents.md)) to determine whether the system can enforce signing permissions and transaction limits independently of the model.

[Appendix D](../16_appendix/D_owasp_agentic_crosswalk.md) maps each item in the OWASP agent security threat list (T1–T17) and the *OWASP Top 10 For Agentic Applications 2026* (ASI01–ASI10) to the relevant chapters of this book.

> **⚠️ Ethical Boundaries** This part examines tool call abuse, memory poisoning, and breaches of trust chains across multiple agents to help agent developers identify and fix security weaknesses in their own systems. Carrying out similar attacks against third-party systems without authorization violates the law and terms of service. For the full statement, see [Ethical Boundaries and Responsible Disclosure at the Start of Chapter 4](../04_prompt_injection/README.md).
