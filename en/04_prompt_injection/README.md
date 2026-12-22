# Chapter 4 Prompt Injection Attacks and Defenses

The OWASP LLM Top 10 (2026) lists prompt injection as LLM01 (see [Chapter 3](../03_frameworks/README.md)). It arises because models do not distinguish instructions from data. Any text that enters the context, whether it comes from a user, a web page, an email, or a search result, may be followed as an instruction. This cannot yet be eliminated inside the model, so the chapter puts the same question to every defense. If an attacker can already make the model output anything, does the defense still hold?

[Chapter 5](../05_jailbreak/README.md) covers the related problem of jailbreaking. This chapter concentrates on injection surfaces and context boundaries. Chapter 5 concentrates on how strategies for circumventing safety alignment have evolved.

> **⚠️ Ethical Boundaries and Responsible Disclosure** — The descriptions of attack techniques in this chapter, Chapters 5 through [7](../07_rag_security/README.md), and [Chapter 12](../12_agent_attack_surface/README.md) are intended solely for security research, defensive assessments, and explicitly authorized red team testing. Before publicly releasing, reproducing, or adapting an attack proof of concept (PoC), follow your organization’s responsible disclosure process. Notify affected model providers and deployers, and allow a reasonable period for remediation. Attacks against unauthorized targets violate applicable laws in the relevant jurisdiction and the terms of service. The code and sample payloads in the relevant chapters of this book assume lawful, authorized use.

## Learning Objectives

After reading this chapter, you should be able to:

1. Identify, for a given injection path, who the attacker is, where the payload sits, who is harmed, and whether multiple users can be affected.
2. Determine whether a defense is probabilistic or deterministic.
3. Assess whether an evaluation of a defense is adequate. Does the attacker know how the defense works? Are multiple attempts allowed? Does the evaluation include human red teaming? Does it also report utility? Does it distinguish between static and adaptive evaluations?

## Reading Guide

Start with [4.1](4.1_principles.md) to identify which inputs the attacker controls. Then compare the two paths, direct input ([4.2](4.2_direct_injection.md)) and external material ([4.3](4.3_indirect_injection.md)). [4.4](4.4_case_studies.md) examines these paths and their consequences through publicly documented cases. Use those findings to assess the defenses and evaluations in [4.5](4.5_injection_defense.md). Finally, [4.6](4.6_long_context_risks.md) examines the coverage and cost issues that long contexts introduce.
