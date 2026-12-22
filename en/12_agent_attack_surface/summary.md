## Chapter Summary

**Anything an agent reads can be an entry point for an attack. Whether content is trustworthy depends on its author and derivation, not on where it is stored, and checks outside the model must authorize every consequential action.**

- **Tools** ([12.1](12.1_tool_security.md)): Validate arguments as attacker-controlled input, and treat tool descriptions and results as untrusted data. An MCP startup command amounts to code execution. A token must be valid for only one server and never be passed through.
- **Skills** ([12.2](12.2_agent_skills.md)): The malicious payload often sits in the documentation. Review both code and instructions, and check memory after uninstalling a skill.
- **Memory** ([12.3](12.3_memory_poisoning.md)): A single injection can have lasting effects. Content screening does not stop plainly worded false statements, and signatures do not stop external content written through legitimate channels. Record derivation and control writes as well.
- **URLs and screens** ([12.4](12.4_url_exfiltration.md), [12.5](12.5_computer_use_browser.md)): Data leaks the moment a request goes out, so check before sending it. GUI agents use the user’s signed-in sessions, so isolate those sessions and check each action.
- **Human review** ([12.6](12.6_human_layer.md)): A flood of requests can overwhelm reviewers, and the model’s account can mislead them. Limit the number of confirmations and show the actual parameters and their sources.
- **Multi-agent systems** ([12.7](12.7_multi_agent_security.md)): Treat every peer message as untrusted data. A signature proves who sent a message, not that its content is trustworthy or that an action is approved. Delegation must not expand privileges.

### Review and Exercises

1. Inventory the system’s entry points. Include at least tool descriptions, skill scripts, memory, links, screen content, and peer messages. For each entry, record the author and the actions it can trigger.
2. Suppose a malicious skill has been uninstalled. List the memory, configuration, credentials, and derived records that still need inspection.
3. Examine a signed peer message. Identify separate evidence for identity authentication, content provenance, and authorization of the action.
