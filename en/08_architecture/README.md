# Chapter 8 Security Architecture Design

Security architecture defines how data moves through a system, what each component may do, and which restrictions survive a control failure. The threat model should cover development, data protection, and the supply chain as well as runtime controls.

## Learning Objectives

After reading this chapter, you should be able to:

1. Explain how independent controls limit the impact of a failure at any one layer. Prioritize defenses for common threats.
2. Choose a gateway, sandwich, proxy, isolation, zero trust, or multimodel review pattern for the application. Identify when an agent must separate control flow from data flow.
3. Define permissions for capabilities, tools, and data. Match confirmation requirements to the impact and reversibility of each agent action.
4. List the security activities required at each stage of the lifecycle, from requirements and design through development, testing, deployment, and operations.
5. Select a combination of privacy-enhancing technologies based on data sensitivity and establish provenance and integrity checks for models, dependencies, and plugins.

## Reading Guide

Use [8.1](8.1_defense_depth.md) and [8.2](8.2_architecture_patterns.md) to identify defenses and architectural patterns. [8.3](8.3_access_control.md) translates them into permissions for resources and actions. The design must also cover the delivery process ([8.4](8.4_security_sdlc.md)), data protection ([8.5](8.5_privacy_enhancing.md)), and the provenance of models, dependencies, and services ([8.6](8.6_supply_chain.md)).
