# Chapter 1 Introduction to Large Language Model Security

A large language model (LLM) generates text probabilistically. It can make mistakes on its own, and content in its input can steer it. Once an LLM is part of a customer support, coding, or question-answering system, the consequences depend on what data it can read and what actions it can take. This chapter therefore starts with assets, trust boundaries, and permissions, and then examines how attackers exploit the model.

## Learning Objectives

After reading this chapter, you should be able to:

1. Explain the security risks that follow from each of four technical characteristics of LLMs.
2. Distinguish incidents, vulnerability disclosures, and research demonstrations, and state how strong a conclusion each supports.
3. Judge whether a traditional security control still works in an LLM system and, if it does not, explain why.
4. Analyze a specific threat by attack stage, security objective, and attack vector, map it to an OWASP risk category, and identify the attack conditions that still need verification.
5. Answer four threat modeling questions about an LLM application. What are its core assets? Where are its trust boundaries? What can the model do? Which scenarios pose the greatest risk?

## Reading Path

Start with the generation process in [1.1](1.1_llm_overview.md). Identify the assets and consequences in the incidents described in [1.2](1.2_why_security_matters.md), then use [1.3](1.3_llm_vs_traditional.md) to determine which traditional controls still apply. [1.4](1.4_threat_landscape.md) explains how to classify and prioritize threats.
