# Chapter 1 Introduction to Large Language Model Security

A large language model (LLM) generates output from the parameters it learned during training and the context it receives at runtime. Customer support, coding, and question-answering systems that use LLMs must protect data, restrict actions, and handle incorrect outputs. This chapter draws on model behavior and documented incidents to show how to identify assets, trust boundaries, and threats.

## Learning Objectives

After reading this chapter, you should be able to:

1. Explain four core technical characteristics of LLMs (probabilistic generation, context dependence, fixed knowledge and hallucinations, and black-box behavior) and identify the security risks associated with each.
2. Use real incidents and vulnerability disclosures to explain the financial, reputational, legal, and social consequences of LLM security incidents and the trade-offs between security and usability.
3. Distinguish traditional security principles that still apply to LLMs (defense in depth, least privilege, and others) from challenges specific to LLMs (ambiguous input boundaries, confusion between instructions and data, probabilistic output, and others).
4. Analyze a specific threat along three dimensions—attack stage, security objective, and attack vector—map it to an OWASP risk category, and identify the attack conditions that still need verification.
5. Answer four threat modeling questions about an LLM application. What are its core assets? Where are its trust boundaries? What can the model do? Which scenarios pose the greatest risk?

## Reading Path

Start with the generation process in [1.1](1.1_llm_overview.md). Identify the assets and consequences in the incidents described in [1.2](1.2_why_security_matters.md), then use [1.3](1.3_llm_vs_traditional.md) to determine which traditional controls still apply. [1.4](1.4_threat_landscape.md) explains how to classify and prioritize threats.
