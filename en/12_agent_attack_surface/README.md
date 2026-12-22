# Chapter 12 The Agent Attack Surface

An attacker may have written any of the tool descriptions, skill files, memory entries, web pages, screen text, and peer messages an agent reads, and may even exploit human confirmation to get an action executed. One judgment runs through this chapter: whether content is trustworthy depends on who wrote it and what it was derived from, not on where it is stored. Map the attack surface by checking the boundaries as content enters the system, persists, moves between components, and triggers actions.

## Learning Objectives

After reading this chapter, you should be able to:

1. List every entry point for untrusted content in your system and identify the sources it currently trusts based on where the content is stored rather than who wrote it.
2. Explain the risks posed by tool descriptions, MCP startup commands, and OAuth tokens, along with the corresponding safeguards: pinning description hashes, running local servers in a sandbox, binding tokens to their audience, and never passing them through.
3. Decide what to check before installing a skill, writing to memory, or sending a request: scans of both code and documentation, provenance and write controls for memory, and whether all outbound traffic goes through a single default-deny proxy.
4. Distinguish the question a signature can answer, “Who sent this message?”, from the one it cannot, “Can this message be trusted?” Use that distinction to constrain messages and permission delegation between agents.
5. Explain how approval fatigue and human manipulation weaken human review, what a confirmation interface should display, and what each approval should be bound to.

## Reading Guide

Tools and skills ([12.1](12.1_tool_security.md), [12.2](12.2_agent_skills.md)) introduce both executable capabilities and instructions the model reads. Memory ([12.3](12.3_memory_poisoning.md)) carries their influence into later tasks. The sections on URLs and screens ([12.4](12.4_url_exfiltration.md), [12.5](12.5_computer_use_browser.md)) show how data can leave the system through page visits and clicks. The sections on human review and messages from other agents ([12.6](12.6_human_layer.md), [12.7](12.7_multi_agent_security.md)) examine whether authorization is passed on incorrectly or misinterpreted.

> **⚠️ Ethical Boundaries**: This chapter examines attack surfaces to help agent developers identify and fix security weaknesses in their own systems. Carrying out similar attacks against others’ systems without authorization violates the law and terms of service. For the full statement, see [Ethical Boundaries and Responsible Disclosure at the Start of Chapter 4](../04_prompt_injection/README.md).
