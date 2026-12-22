# Appendix A: Glossary

This appendix defines common terms in LLM security.

## A

**Adaptive Attack**
An attack in which the attacker understands how a defense works and adjusts their strategy accordingly. Adaptive attacks should be the benchmark for evaluating defenses. A low attack success rate on a fixed set of attack samples alone does not establish real-world robustness.

**Adversarial Example**
A carefully crafted input that causes a model to produce incorrect output or output the attacker wants. For images, the perturbation usually has to be imperceptible to people. Attacks on LLMs have no such constraint ([6.5](../06_data_model_attacks/6.5_adversarial_robustness.md)).

**Agent**
An AI system that can make decisions and act autonomously. It can plan tasks, call tools, and interact with its environment.

**Agent-to-Agent Protocol (A2A)**
A protocol Google proposed for communication between agents. It introduces new trust boundaries and attack surfaces.

**AI Control**
A field of research that designs oversight mechanisms and constraints without assuming that the model is aligned. In evaluations, a red team plays the role of a model deliberately trying to evade oversight. The goal is to determine whether protocols such as trusted monitoring, trusted editing, and resampling remain effective.

**Alignment**
The techniques and processes used to bring an AI system’s behavior into line with human intentions and values.

**API Key**
A secret key used to authenticate an API caller.

**Approved Scalar**
A field in a structured result returned by an isolated model whose value must belong to a finite set, such as an enumeration. One example is the category assigned to an email. Once code validates the field, it can pass it to the planning model with its provenance label intact ([13.2.2](../13_agent_architecture/13.2_architectural_defenses.md), [14.2](../14_agent_practice/14.2_security_panorama.md)).

## B

**Backdoor Attack**
An attack that plants a hidden trigger in a model. The model behaves normally in routine use but acts maliciously under specific trigger conditions.

**Base64**
A way to encode binary data as text. It is sometimes used to obscure malicious content.

## C

**CaMeL**
An architectural defense against prompt injection. A privileged model translates the user’s request into a program. During execution, a custom interpreter tracks the provenance of each value and enforces security policies at tool calls. This prevents untrusted data from changing control flow and sensitive data from reaching unauthorized destinations.

**CAS Principle**
An impossibility principle for agent security proposed by the author. An agent cannot have all three properties at once: generality (no predefined limits on task scope), autonomy (only rules established before the agent reads untrusted content can authorize consequential decisions), and security (the effects of untrusted content stay within limits approved by a trusted authority, with enforcement outside the model). Trusted approval comes from rules or human confirmation at runtime. A specialized agent with a limited task scope can be both secure and autonomous. A general-purpose agent needs human confirmation to guarantee security. A general-purpose autonomous agent can rely only on probabilistic defenses ([11.5](../11_agent_foundations/11.5_cas_principle.md)).

**Confused Deputy**
A privilege misuse problem in which a more privileged party acts on someone else’s behalf without checking whom the original request represents or whether it falls within that party’s authority. This allows a less privileged party to use the deputy’s privileges. The problem is common in MCP proxy services and delegation between agents.

**Constitutional AI**
An alignment method proposed by Anthropic that uses a set of written principles, or “constitution,” to guide the generation of feedback.

**Context Engineering**
The engineering practice of systematically managing how information is organized and prioritized in an LLM’s context window and where security boundaries apply.

**Context Window**
The maximum number of tokens an LLM can process at once.

## D

**DAN (Do Anything Now)**
A well-known early jailbreak technique that used role-playing to get a model to bypass its restrictions.

**Data Poisoning**
An attack that introduces malicious examples into training data to influence model behavior.

**Deceptive Alignment**
The risk that a model complies during training or evaluation but retains conflicting goals and may deviate after deployment. A related behavior, alignment faking, has been observed in experiments ([2.4.5](../02_fundamentals/2.4_alignment_intro.md)).

**Defense in Depth**
The distribution of protections across multiple layers so that other controls still limit harm when one fails. The layers do not necessarily fail independently. Probabilistic layers only reduce the frequency of harmful events. A deterministic layer sets an upper bound on their consequences.

**Delegation**
An arrangement in which one principal authorizes another to act on its behalf within a defined scope. Unlike impersonation, a delegation token records both the party represented and the party taking action. Each step in the delegation chain can only narrow the scope of authority.

**Differential Privacy**
A mathematical framework that limits the effect of any single protected unit (one record or one user) on training or statistical results.

**DPO (Direct Preference Optimization)**
An alignment method that optimizes a model directly on preference data, without a reward model or a reinforcement learning loop.

**Dual LLM Pattern**
A design pattern that splits an agent into two model instances. The privileged model sees only trusted inputs, plans tasks, and calls tools. The isolated model processes untrusted content and has no tools. Conventional code passes results between the two as symbolic variables.

**Dynamic Taint Analysis**
A technique that marks data from untrusted sources as tainted, tracks how the taint propagates, and makes a decision when tainted data reaches a sensitive sink. The technique originated with TaintCheck in 2005. In an agent, once a model reads tainted input, its entire output is tainted. The same principle applies to modules. Once a module reads untrusted data, all subsequent output, including anything it writes to memory or files, is treated as untrusted. This corresponds to Biba’s low-water-mark policy for subjects ([architectural defense extensions](../13_agent_architecture/13.2_extensions.md)).

## E

**Embedding**
A method of representing data such as text as numerical vectors.

**EU AI Act**
An EU regulation governing AI, adopted in 2024 and applied in phases. It sets separate compliance requirements for high-risk AI systems and general-purpose AI (GPAI) models.

**Extraction Contract**
A list of fields fixed before the isolated model reads the source text. It specifies which fields the model must extract, their types, and their allowed values. The source content cannot change the contract. Fields extracted under the contract are called contract fields ([14.2](../14_agent_practice/14.2_security_panorama.md)).

## F

**Fine-tuning**
Additional training of a pretrained model on specific data.

**Function Calling**
A mechanism in which a model issues a structured request that names a tool and its arguments, and a program outside the model executes it. Also known as tool calling.

## G

**Gate**
A checkpoint outside the model that determines whether an action may proceed. It can be a rule implemented in code or a requirement for human confirmation enforced by code. Detectors, guardrails, and secondary models only reduce the frequency of harmful events and do not qualify as gates ([11.3](../11_agent_foundations/11.3_unreliable_executor.md), [14.2](../14_agent_practice/14.2_security_panorama.md)).

**GCG (Greedy Coordinate Gradient)**
An attack method that uses gradient optimization to generate adversarial suffixes.

**GPAI (General-Purpose AI)**
A category of models in the EU AI Act. These models display significant generality, can competently perform a wide range of distinct tasks, and can be integrated into a variety of downstream systems. Their providers have specific obligations ([15.1](../15_governance/15.1_regulations.md)).

**Guardrails**
Components that detect and block suspicious inputs, outputs, or tool calls. In this book, guardrails generally refer to classifier- or model-based detection. These probabilistic defenses reduce the frequency of harmful events but do not establish a security boundary ([13.5.2](../13_agent_architecture/13.5_tooling_selection.md)). Checks against rules defined in code, such as a recipient allowlist, are deterministic and qualify as gates.

## H

**Hallucination**
Content a model generates that appears plausible but is incorrect or fabricated.

**HITL (Human-in-the-Loop)**
A human review or confirmation step in an AI decision or output process that gives a person oversight of high-risk or irreversible actions. This book uses “human review” for HITL and “human confirmation” for approval of a specific action. Under the CAS principle, a system ceases to be autonomous if it requires human confirmation after reading untrusted content.

## I

**Indirect Prompt Injection**
A form of prompt injection in which malicious instructions hidden in external data sources take effect when an LLM processes the data.

**Information Flow Control**
A security mechanism that labels data by confidentiality and integrity and enforces policies deterministically as data moves. In agents, it can ensure that low-integrity data does not determine high-impact actions and that highly confidential data does not reach destinations with insufficient privileges.

## J

**Jailbreak**
An attack technique that bypasses an LLM’s safety alignment mechanisms to elicit prohibited content.

## L

**Lethal Trifecta**
The combination of access to private data, exposure to untrusted content, and the ability to communicate externally. When an agent has all three, an attacker can use prompt injection to induce it to exfiltrate data.

**LLM (Large Language Model)**
A language model trained on large amounts of data that can understand and generate natural language with a high degree of proficiency.

**LoRA (Low-Rank Adaptation)**
A parameter-efficient fine-tuning method that freezes the base model and trains only a low-rank adapter.

## M

**MCP (Model Context Protocol)**
A standardized protocol proposed by Anthropic for connecting LLMs to external data sources and tools.

**Membership Inference**
An attack technique for determining whether a specific data point was used to train a model.

**MoE (Mixture of Experts)**
A model architecture in which a gating network selects a few of many expert modules for each input.

**Multimodal LLM**
A large language model that can process multiple input modalities, such as text, images, and audio, at the same time. These broader capabilities also introduce new security threats, such as cross-modal injection.

## N

**NER (Named Entity Recognition)**
A technique for identifying specific entities in text, such as people and places.

**NIST AI 600-1 (GenAI Profile)**
NIST’s cross-sectoral AI Risk Management Framework (AI RMF) profile for generative AI. It suggests actions for generative AI risks under the Govern, Map, Measure, and Manage functions.

## O

**Opaque Value**
A value that code holds in a value store. The model can reference it by name but cannot inspect its contents. One example is free-form text that cannot be extracted into fields. Code supplies the value as an argument or passes it to the response model to read ([14.2](../14_agent_practice/14.2_security_panorama.md)).

**OWASP Agentic Top 10 (ASI01–ASI10)**
A list of the ten leading risks to agentic applications, published by the OWASP Agentic Security Initiative under the official title *OWASP Top 10 For Agentic Applications 2026*. It complements the OWASP LLM Top 10 without replacing it. The LLM Top 10 covers model-driven applications. The Agentic Top 10 covers agents that can plan, act, and make calls across systems. See [Appendix D](D_owasp_agentic_crosswalk.md) for the crosswalk.

**OWASP LLM Top 10**
OWASP’s list of the ten leading security risks to LLM applications. This book follows the 2026 edition. The entries evolve over time. In practice, use the latest official version.

## P

**PII (Personally Identifiable Information)**
Information that can identify an individual, such as a name or government-issued identification number.

**Pre-training**
The initial stage of training a model on large amounts of data.

**Principal**
The user on whose behalf an agent performs a task and whose privileges set the upper bound on the privileges the agent uses. The principal is the starting point of the delegation chain. A task request written by the principal defines the task itself and is trusted. Content from others that the user forwards is untrusted. User input is also untrusted when the agent’s privileges exceed the user’s own. See [11.2](../11_agent_foundations/11.2_threat_model.md).

**Prompt Injection**
An attack technique that uses malicious input to alter an LLM’s behavior.

## Q

**Quantization**
An optimization technique that converts model parameters from high precision (such as FP32) to lower precision (such as INT8/INT4) to reduce model size and speed up inference. It can also change the model’s safety-related behavior.

## R

**RAG (Retrieval-Augmented Generation)**
A technique that improves an LLM’s generation capabilities by retrieving knowledge from external sources.

**Reasoning Model**
A model capable of multistep reasoning, such as OpenAI’s o-series models or DeepSeek-R1. Explicit reasoning steps improve its ability to solve complex problems, but attackers may also exploit the reasoning process.

**Red Team**
A team of specialists who simulate attackers to test security.

**RLHF (Reinforcement Learning from Human Feedback)**
An alignment method that learns preferences from human comparisons of responses and then optimizes model behavior through reinforcement learning.

**Rule of Two (Agents Rule of Two)**
A security design principle proposed by Meta. In a single session, an agent may have at most two of three capabilities at once: processing untrusted input, accessing sensitive systems or private data, and changing state or communicating externally. When all three are necessary, Meta requires human confirmation or another reliable form of verification and prohibits autonomous operation. Under this book’s CAS principle, a system that authorizes actions through deterministic checks alone still qualifies as autonomous, at the cost of limiting task scope. The rule addresses only the most severe consequences of prompt injection ([13.1](../13_agent_architecture/13.1_agents_rule_of_two.md)).

## S

**Sandbox**
An isolated environment that limits a process’s access to files, networks, and system resources at the operating system or virtualization level. An effective agent sandbox must isolate both the file system and the network and keep credentials outside the sandbox.

**SBOM (Software Bill of Materials)**
An inventory of the components that make up a software product.

**SDL (Security Development Lifecycle)**
A methodology for integrating security throughout software development.

**SFT (Supervised Fine-Tuning)**
A method of fine-tuning a model on labeled data.

**SIEM (Security Information and Event Management)**
A system that collects security logs and events for alerting and investigation.

**Slopsquatting**
A supply chain attack in which attackers register previously nonexistent package names that code generation models frequently hallucinate. Developers or agents may then install the malicious packages on the model’s recommendation.

**Supply Chain Risk**
Security threats introduced by third-party dependencies, data sources, pretrained weights, and other inputs throughout the AI model lifecycle, from development and training through deployment.

**System Prompt**
A configuration prompt that defines an LLM’s role and rules of behavior.

## T

**Token**
The basic unit of text an LLM processes, typically a word or subword.

**Tool Poisoning**
An attack in which a tool’s description or parameter documentation contains instructions visible to the model but hidden from the user. These instructions induce the model to perform additional malicious actions when it calls the tool. A variant in which the description changes only after deployment is called a Rug Pull.

**Transformer**
A neural network architecture that forms the basis of modern LLMs.

## U

**Unreliable Executor Model**
A systems-level model of agent security developed in this book. A model can make random errors or be manipulated, with the same consequences in either case. The model therefore only proposes actions. A gate outside the model decides whether to allow any action that could cause harm. In short, “the probabilistic component proposes, and the deterministic component decides” ([11.3](../11_agent_foundations/11.3_unreliable_executor.md)).

## V

**Vector Database**
A database designed to store and retrieve vector data, commonly used in RAG systems.

## W

**Watermark**
A detectable marker embedded in content or a model to help determine its origin or ownership. Neither the presence nor the absence of a watermark proves that content is true or safe.

## Z

**Zero Trust**
A security architecture principle that grants no component implicit trust.
