# Chapter 12 The Agent Attack Surface

Untrusted content can come from tool descriptions, skill files, memory, web pages, screens, or messages from other agents. Even a human reviewer may approve an action on the strength of untrusted material. Map the attack surface by tracing how content enters the system, where it persists, and which actions it can trigger. Storing content internally does not make it trustworthy.

## Learning Objectives

After reading this chapter, you should be able to:

1. Compile a complete inventory of entry points for untrusted content in your system, including tool descriptions, memory, and messages from other agents. Identify sources the system trusts based on where the content is stored rather than who wrote it.
2. Explain the risks posed by tool descriptions, MCP startup commands, and OAuth tokens, along with the corresponding safeguards. These include pinning description hashes, running local servers in a sandbox, binding tokens to their intended audience, and never passing tokens through.
3. Identify what to check when installing skills, writing to memory, and sending outbound requests. Check whether the system scans both code and documentation, tracks the provenance of memory entries and controls writes, and routes all outbound requests through a single default-deny proxy.
4. Distinguish the question a signature can answer, “Who sent this message?”, from the one it cannot, “Can this message be trusted?” Use that distinction to restrict messaging channels and permission delegation between agents.
5. Explain how approval fatigue and manipulation of human reviewers can weaken human oversight, what a confirmation interface should display, and what each approval should be bound to.

## Reading Guide

Tools and skills ([12.1](12.1_tool_security.md), [12.2](12.2_agent_skills.md)) introduce both executable capabilities and instructions the model reads. Memory ([12.3](12.3_memory_poisoning.md)) carries their influence into later tasks. The sections on URLs and screens ([12.4](12.4_url_exfiltration.md), [12.5](12.5_computer_use_browser.md)) show how data can leave the system through page visits and clicks. The sections on human review and messages from other agents ([12.6](12.6_human_layer.md), [12.7](12.7_multi_agent_security.md)) examine whether authorization is passed on incorrectly or misinterpreted.

> **⚠️ Ethical Boundaries**: This chapter examines attack surfaces to help agent developers identify and fix security weaknesses in their own systems. Carrying out similar attacks against others’ systems without authorization violates the law and terms of service. For the full statement, see [Ethical Boundaries and Responsible Disclosure at the Start of Chapter 4](../04_prompt_injection/README.md).
