# Appendix D: OWASP Agent Security Checklist Crosswalk

Use the tables below to find the sections relevant to each item in two OWASP agent security checklists. The threat checklist (T1–T17) supports detailed self-assessment. The ASI Top 10 helps communicate risk priorities to management. Appendix A of the official ASI document maps the two numbering schemes to each other.

## Agent Security Threat Checklist (T1–T17)

The OWASP Gen AI Security Project’s [Agentic AI – Threats and Mitigations](https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/) (Appendix C-77) lists 17 threats to agents. Version 1.0 (2025-02) covered T1–T15. Version 1.1 (2025-12) added T16 and T17 and aligned the checklist with the ASI Top 10.

| OWASP Threat | Coverage in This Book |
|------------|--------------|
| T1 Memory Poisoning | [12.3](../12_agent_attack_surface/12.3_memory_poisoning.md), [12.7.3](../12_agent_attack_surface/12.7_multi_agent_security.md) |
| T2 Tool Misuse | [12.1](../12_agent_attack_surface/12.1_tool_security.md) |
| T3 Privilege Escalation | [11.7](../11_agent_foundations/11.7_permission_governance.md), [12.1.5](../12_agent_attack_surface/12.1_tool_security.md), [12.1.8](../12_agent_attack_surface/12.1_tool_security.md), [12.7.2](../12_agent_attack_surface/12.7_multi_agent_security.md), [13.4.3](../13_agent_architecture/13.4_agent_identity.md) |
| T4 Resource Overload | [3.1.7](../03_frameworks/3.1_owasp_top10.md) (LLM06), [11.2](../11_agent_foundations/11.2_threat_model.md) |
| T5 Cascading Hallucinations | [12.7.5](../12_agent_attack_surface/12.7_multi_agent_security.md), [11.6.2](../11_agent_foundations/11.6_typical_failures.md) |
| T6 Intent Tampering and Goal Manipulation | [15.6.6](../15_governance/15.6_emerging_threats.md), [15.6.4](../15_governance/15.6_emerging_threats.md), [14.7](../14_agent_practice/14.7_agentic_misalignment.md) |
| T7 Misalignment and Deceptive Behavior | [14.7](../14_agent_practice/14.7_agentic_misalignment.md), [14.6](../14_agent_practice/14.6_sabotage_ai_control.md), [15.6.5](../15_governance/15.6_emerging_threats.md) |
| T8 Repudiation and Lack of Traceability | [11.8](../11_agent_foundations/11.8_dark_code.md), [13.1.5](../13_agent_architecture/13.1_agents_rule_of_two.md), [13.4.3](../13_agent_architecture/13.4_agent_identity.md) |
| T9 Identity Spoofing and Impersonation | [12.7.4](../12_agent_attack_surface/12.7_multi_agent_security.md), [13.4.4](../13_agent_architecture/13.4_agent_identity.md) |
| T10 Overwhelming Human Reviewers | [12.6](../12_agent_attack_surface/12.6_human_layer.md) |
| T11 Unexpected Remote Code Execution | [6.7](../06_data_model_attacks/6.7_malicious_model_artifacts.md), [12.1.8](../12_agent_attack_surface/12.1_tool_security.md), [12.1.10](../12_agent_attack_surface/12.1_tool_security.md), [13.3](../13_agent_architecture/13.3_sandbox_egress.md), [14.3](../14_agent_practice/14.3_coding_agents.md) |
| T12 Agent Communication Poisoning | [12.7.2](../12_agent_attack_surface/12.7_multi_agent_security.md), [12.7.3](../12_agent_attack_surface/12.7_multi_agent_security.md) |
| T13 Rogue Agents | [12.7.5](../12_agent_attack_surface/12.7_multi_agent_security.md), [14.6](../14_agent_practice/14.6_sabotage_ai_control.md) |
| T14 Human Attacks on Multi-Agent Systems | [12.7.2](../12_agent_attack_surface/12.7_multi_agent_security.md), [13.1.3](../13_agent_architecture/13.1_agents_rule_of_two.md) |
| T15 Human Manipulation | [12.6](../12_agent_attack_surface/12.6_human_layer.md) |
| T16 Inter-Agent Protocol Abuse | [12.7.4](../12_agent_attack_surface/12.7_multi_agent_security.md), [12.1.8](../12_agent_attack_surface/12.1_tool_security.md) |
| T17 Supply Chain Compromise | [12.2.2](../12_agent_attack_surface/12.2_agent_skills.md), [12.2.3](../12_agent_attack_surface/12.2_agent_skills.md), [12.2.4](../12_agent_attack_surface/12.2_agent_skills.md), [12.1.8](../12_agent_attack_surface/12.1_tool_security.md), [14.3.5](../14_agent_practice/14.3_coding_agents.md) |

## OWASP Top 10 For Agentic Applications 2026 (ASI01–ASI10)

In December 2025, the OWASP Agentic Security Initiative published *OWASP Top 10 For Agentic Applications 2026* ([Appendix C-94](C_references.md)), which lists the ten leading risks to agentic applications under the identifiers `ASI01`–`ASI10`. It complements the LLM Top 10 (2026) in [3.1](../03_frameworks/3.1_owasp_top10.md). Neither list replaces the other. The 2026 edition of the LLM Top 10 draws the distinction as follows. When a model serves as an application component, the LLM checklist covers the risks. When a model acts as an agent that can call tools, retain memories across sessions, and cause downstream effects, the ASI checklist covers the risks. The identifiers and English names in the table below come from the official PDF. They are recorded in the [framework crosswalk](https://github.com/yeasy/ai_security_guide/blob/main/data/framework_crosswalk.json) and validated by a common script.

| Official Identifier and English Name | Description | Coverage in This Book |
|--------------------|----------|--------------|
| ASI01 Agent Goal Hijack | Hijacking an agent’s goals | [11.6.1](../11_agent_foundations/11.6_typical_failures.md), [13.1](../13_agent_architecture/13.1_agents_rule_of_two.md), [13.2](../13_agent_architecture/13.2_architectural_defenses.md), [4.3](../04_prompt_injection/4.3_indirect_injection.md), [4.1](../04_prompt_injection/4.1_principles.md) |
| ASI02 Tool Misuse and Exploitation | Misuse and exploitation of tools | [12.1](../12_agent_attack_surface/12.1_tool_security.md), [11.6.2](../11_agent_foundations/11.6_typical_failures.md) |
| ASI03 Identity and Privilege Abuse | Abuse of identities and privileges | [13.4](../13_agent_architecture/13.4_agent_identity.md), [11.7](../11_agent_foundations/11.7_permission_governance.md), [12.1.8](../12_agent_attack_surface/12.1_tool_security.md), [8.3.4](../08_architecture/8.3_access_control.md), [8.3.6](../08_architecture/8.3_access_control.md) |
| ASI04 Agentic Supply Chain Vulnerabilities | Vulnerabilities in the agent supply chain | [12.2](../12_agent_attack_surface/12.2_agent_skills.md), [12.1.8](../12_agent_attack_surface/12.1_tool_security.md), [14.3.4](../14_agent_practice/14.3_coding_agents.md), [14.3.5](../14_agent_practice/14.3_coding_agents.md), [8.6.5](../08_architecture/8.6_supply_chain.md), [6.7](../06_data_model_attacks/6.7_malicious_model_artifacts.md) |
| ASI05 Unexpected Code Execution (RCE) | Unexpected code execution (RCE) | [13.3](../13_agent_architecture/13.3_sandbox_egress.md), [14.3](../14_agent_practice/14.3_coding_agents.md), [6.7](../06_data_model_attacks/6.7_malicious_model_artifacts.md), [12.1.10](../12_agent_attack_surface/12.1_tool_security.md) |
| ASI06 Memory & Context Poisoning | Poisoning of memory and context | [12.3](../12_agent_attack_surface/12.3_memory_poisoning.md), [7.2](../07_rag_security/7.2_knowledge_base_poisoning.md), [12.7.3](../12_agent_attack_surface/12.7_multi_agent_security.md), [4.6](../04_prompt_injection/4.6_long_context_risks.md) |
| ASI07 Insecure Inter-Agent Communication | Insecure communication between agents | [12.7.3](../12_agent_attack_surface/12.7_multi_agent_security.md), [12.7.4](../12_agent_attack_surface/12.7_multi_agent_security.md), [12.7.2](../12_agent_attack_surface/12.7_multi_agent_security.md) |
| ASI08 Cascading Failures | Cascading failures | [12.7.5](../12_agent_attack_surface/12.7_multi_agent_security.md), [12.7.2](../12_agent_attack_surface/12.7_multi_agent_security.md), [4.3.9](../04_prompt_injection/4.3_indirect_injection.md), [10.5](../10_operations/10.5_fallback_strategy.md) |
| ASI09 Human-Agent Trust Exploitation | Exploitation of trust between humans and agents | [12.6](../12_agent_attack_surface/12.6_human_layer.md) |
| ASI10 Rogue Agents | Agents that operate outside intended controls | [12.7.5](../12_agent_attack_surface/12.7_multi_agent_security.md), [14.7](../14_agent_practice/14.7_agentic_misalignment.md), [14.6](../14_agent_practice/14.6_sabotage_ai_control.md) |
