# Chapter 4 Prompt Injection Attacks and Defenses

The OWASP LLM Top 10 (2026) lists prompt injection as LLM01 (see [Chapter 3](../03_frameworks/README.md)). Malicious instructions in model inputs can change behavior, undermine safeguards, or expose sensitive information. This chapter examines how untrusted text enters the context, where trust boundaries lie, and what guarantees each defense provides. [Chapter 5](../05_jailbreak/README.md) examines the related problem of jailbreaking and how threats to safety alignment have evolved.

> **⚠️ Ethical Boundaries and Responsible Disclosure** — The descriptions of attack techniques in this chapter, Chapters 5 through [7](../07_rag_security/README.md), and [Chapter 12](../12_agent_attack_surface/README.md) are intended solely for security research, defensive assessments, and explicitly authorized red team testing. Before publicly releasing, reproducing, or adapting an attack proof of concept (PoC), follow your organization’s responsible disclosure process. Notify affected model providers and deployers, and allow a reasonable period for remediation. Attacks against unauthorized targets violate applicable laws in the relevant jurisdiction and the terms of service. The code and sample payloads in the relevant chapters of this book assume lawful, authorized use.

## Learning Objectives

After reading this chapter, you should be able to:

1. Explain why prompt injection arises from a model’s inability to distinguish instructions from data and why parameterized queries cannot eliminate it as they can SQL injection.
2. Distinguish direct from indirect injection and explain how they differ in the attacker’s role, payload location, victims, and scale.
3. Recognize common injection techniques and entry points, including role-playing, encoding and obfuscation, gradual manipulation over multiple turns, RAG knowledge base poisoning, hidden webpage text, and calendar invitations.
4. Determine whether a defense is probabilistic or deterministic. If an attacker can make the model produce arbitrary output, does the defense still hold?
5. Assess whether an evaluation of a defense is adequate. Does the attacker know how the defense works? Are multiple attempts allowed? Does the evaluation include human red teaming? Does it also report utility? Does it distinguish between static and adaptive evaluations?

## Reading Guide

Start with [4.1](4.1_principles.md) to identify which inputs the attacker controls. Then compare the two paths, direct input ([4.2](4.2_direct_injection.md)) and external material ([4.3](4.3_indirect_injection.md)). [4.4](4.4_case_studies.md) examines these paths and their consequences through publicly documented cases. Use those findings to assess the defenses and evaluations in [4.5](4.5_injection_defense.md). Finally, [4.6](4.6_long_context_risks.md) examines the coverage and cost issues that long contexts introduce.
