# Appendix B: Security Tools and Resources

This index covers open-source projects, research prototypes, cloud services, and learning resources for LLM and agent security. Before choosing a tool, check its documentation, repository status, and release history. [Section 13.5](../13_agent_architecture/13.5_tooling_selection.md) compares tool categories, documented limitations, and maintenance status.

## Security Testing Tools

### Red Teaming and Security Assessment

| Tool | Description | Status | Link |
|----------|------|------|------|
| Garak | NVIDIA’s tool for detecting LLM vulnerabilities and conducting red team assessments | Actively maintained | [NVIDIA/garak](https://github.com/NVIDIA/garak) |
| promptfoo | Framework for prompt testing, evaluation, and red teaming | Actively maintained | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) |
| PyRIT | Microsoft’s red teaming framework for generative AI (Python Risk Identification Tool) | Actively maintained | [microsoft/PyRIT](https://github.com/microsoft/PyRIT) |
| DeepTeam | Confident AI’s open-source LLM red teaming framework, covering vulnerability templates, attack orchestration, and reporting | Actively maintained | [confident-ai/deepteam](https://github.com/confident-ai/deepteam) |
| AgentDojo | Dynamic benchmark for evaluating prompt injection attacks and defenses in tool-using agents, with 97 tasks and 629 security test cases. It provides an evaluation environment and cannot scan your own systems. | Research benchmark | [ethz-spylab/agentdojo](https://github.com/ethz-spylab/agentdojo) |
| ASB (Agent Security Bench) | Benchmark for agent attacks and defenses covering prompt injection, memory poisoning, PoT backdoors, and hybrid attacks, with 11 defenses. See [10.6.6](../10_operations/10.6_modern_redteam_tools.md). | Research benchmark (ICLR 2025) | [agiresearch/ASB](https://github.com/agiresearch/ASB) |
| Inspect | Open-source evaluation framework developed by the UK AI Security Institute and Meridian Labs. Its three components are datasets, solvers, and scorers. It supports tool calls, agents, and Docker sandboxes. The companion inspect_evals package includes implementations of AgentDojo, AgentHarm, and other benchmarks. | Actively maintained | [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) |
| Claude Security | Anthropic’s tool for scanning codebases for vulnerabilities and suggesting patches. See the official product page for model versions and access details. | Public Beta (Claude Enterprise) | [Anthropic](https://claude.com/product/claude-security) |
| ART | Machine learning security toolkit covering adversarial examples, poisoning, model extraction, and more. Its scope extends beyond LLMs. | Actively maintained | [Trusted-AI/adversarial-robustness-toolbox](https://github.com/Trusted-AI/adversarial-robustness-toolbox) |
| HarmBench | Standardized framework for evaluating automated red teaming and refusal robustness | Research framework | [centerforaisafety/HarmBench](https://github.com/centerforaisafety/HarmBench) |
| JailbreakBench | Open benchmark for jailbreak attacks and defenses, with 100 harmful behaviors, 100 benign behaviors, a repository of jailbreak prompts, judges, and a [leaderboard](https://jailbreakbench.github.io/) | Research benchmark (NeurIPS 2024). The last commit to the code repository was in March 2025. | [JailbreakBench/jailbreakbench](https://github.com/JailbreakBench/jailbreakbench) |
| HouYi | Automated prompt injection framework for applications that integrate LLMs | Research prototype | [LLMSecurity/HouYi](https://github.com/LLMSecurity/HouYi) |
| AutoDAN | Research implementation of a method for automatically generating jailbreaks | Research implementation | [SheltonLiu-N/AutoDAN](https://github.com/SheltonLiu-N/AutoDAN) |

### Guardrail Frameworks

| Tool | Description | Status | Link |
|----------|------|------|------|
| NeMo Guardrails | NVIDIA’s programmable guardrail framework. It uses Colang to define five types of guardrails for input, retrieval, dialogue, execution, and output. | Actively maintained. Colang 2.0 remains in beta. | [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) |
| Guardrails AI | Framework for input/output validation and structured data validation | Actively maintained. The project has announced the end of hosted remote inference and moved validators to PyPI packages. | [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) |
| LlamaFirewall (Meta) | Guardrail framework that orchestrates Prompt Guard 2, AlignmentCheck (audits agent reasoning and action sequences), and CodeShield (statically analyzes generated code) | MIT license for the framework, Llama license for model weights | [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) |
| Invariant Guardrails | Rule-based agent guardrails that intercept tool calls through an MCP or LLM proxy. Rules can express flows across calls. | Updates to the open-source repository stopped after Snyk acquired the company. The hosted Explorer has shut down. | [Invariant Labs](https://invariantlabs.ai/) |
| OpenAI Guardrails | OpenAI’s Guardrails Python package for configurable input/output validation and moderation | Preview | [openai/openai-guardrails-python](https://github.com/openai/openai-guardrails-python) |

### Guard Models and Injection Detection

See [Section 9.2.9](../09_io_protection/9.2_output_moderation.md) for how open-source guard models are classified, what they assess, and what to consider when selecting one.

| Tool | Description | Status | Link |
|----------|------|------|------|
| Meta Llama Guard 4 | 12B multimodal safety classifier that evaluates inputs and outputs against MLCommons harm categories S1 through S13, plus S14 for code interpreter abuse | Actively maintained, Llama 4 Community License | [meta-llama/Llama-Guard-4-12B](https://huggingface.co/meta-llama/Llama-Guard-4-12B) |
| Meta Llama Prompt Guard 2 | Classifier for prompt injection and jailbreak detection. The 86M version is based on mDeBERTa and supports multiple languages. The 22M version is based on DeBERTa-xsmall and has weaker multilingual performance. Released with Llama 4 in April 2025. | Actively maintained, Llama 4 Community License | [meta-llama/Llama-Prompt-Guard-2-86M](https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M) |
| IBM Granite Guardian 3.3 | 8B guard model that assesses harmful content and jailbreaks, RAG hallucinations (context relevance, groundedness, and answer relevance), and function-call hallucinations. It can optionally output its reasoning. | Actively maintained, Apache 2.0 | [ibm-granite/granite-guardian-3.3-8b](https://huggingface.co/ibm-granite/granite-guardian-3.3-8b) |
| Google ShieldGemma / ShieldGemma 2 | 2B, 9B, and 27B text classifiers covering four categories: sexually explicit content, dangerous content, hate speech, and harassment. ShieldGemma 2 is a 4B image classifier. | Actively maintained, Gemma Terms of Use | [google/shieldgemma-2b](https://huggingface.co/google/shieldgemma-2b), [google/shieldgemma-2-4b-it](https://huggingface.co/google/shieldgemma-2-4b-it) |
| AI2 WildGuard | 7B model that jointly assesses whether the input is harmful, whether the output is harmful, and whether the output is a refusal | Research model, Apache 2.0 | [allenai/wildguard](https://huggingface.co/allenai/wildguard) |
| Qwen3Guard | 0.6B, 4B, and 8B models with three severity levels (safe, controversial, unsafe); the Stream variant classifies each token during generation; supports 119 languages and dialects | Actively maintained, Apache 2.0 | [Qwen/Qwen3Guard](https://github.com/QwenLM/Qwen3Guard) |
| OpenAI gpt-oss-safeguard | 120b and 20b reasoning models that read a developer-written policy at inference time and return a decision with its reasoning | Research preview, Apache 2.0 | [openai/gpt-oss-safeguard-20b](https://huggingface.co/openai/gpt-oss-safeguard-20b) |
| Azure AI Content Safety | Microsoft’s cloud content safety service, including Prompt Shields, which distinguishes user prompt attacks from document attacks | Actively maintained | [Microsoft](https://azure.microsoft.com/en-us/products/ai-services/ai-content-safety) |
| AWS Bedrock Guardrails | AWS cloud guardrail service with content filtering, PII detection, and prompt attack detection. The prompt attack filter does not evaluate tool results. | Actively maintained | [AWS](https://aws.amazon.com/bedrock/guardrails/) |
| Google Cloud Model Armor | Google Cloud runtime protection service that screens prompts, responses, and agent interactions. It checks one turn at a time and does not decode encoded content. | Actively maintained | [Google Cloud](https://cloud.google.com/security/products/model-armor) |
| Rebuff | Prompt injection detection and defense framework | Archived | [protectai/rebuff](https://github.com/protectai/rebuff) |

### Content Moderation

| Tool | Description | Status | Link |
|----------|------|------|------|
| OpenAI Moderation API | Content moderation API | Actively maintained | [OpenAI documentation](https://developers.openai.com/api/docs/guides/moderation) |
| Perspective API | Google’s toxicity detection API | Actively maintained | [Perspective API](https://perspectiveapi.com/) |
| Azure AI Content Safety | Microsoft’s content safety service | Actively maintained | [Microsoft](https://azure.microsoft.com/en-us/products/ai-services/ai-content-safety) |

### Privacy Protection

| Tool | Description | Status | Link |
|----------|------|------|------|
| Presidio | PII detection and de-identification tool originally developed by Microsoft and now under the governance of the community-led Data Privacy Stack organization | Actively maintained | [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) |
| PySyft | Library for privacy-preserving machine learning | Maintained | [OpenMined/PySyft](https://github.com/OpenMined/PySyft) |
| Opacus | Differential privacy library for PyTorch | Actively maintained | [meta-pytorch/opacus](https://github.com/meta-pytorch/opacus) |

## Agent Security Tools by Architectural Placement

The categories and locations correspond to the reference architecture diagram in [Section 14.2](../14_agent_practice/14.2_security_panorama.md). [Section 13.5](../13_agent_architecture/13.5_tooling_selection.md) covers the guarantees each category provides, its documented limitations, and its maintenance status. This section lists only the relevant resources.

| Category | Location in Figure 14-2 | Nature of the Guarantee | Representative Tools |
|------|--------|------------|----------|
| Policy engines | Step 4 (policy gateway) | Deterministic. Rules allow or deny each tool call. | [OPA](https://github.com/open-policy-agent/opa), [Cedar](https://github.com/cedar-policy/cedar), [OpenFGA](https://github.com/openfga/openfga) |
| Guardrail frameworks | Risk scoring in step 4 and egress checks in step 12 (not shown separately in the diagram) | Probabilistic. Detect suspicious inputs and outputs. | See “Guardrail Frameworks” and “Guard Models and Injection Detection” above. |
| LLM and agent gateways | Enforcement points and tool registry in steps 4 and 7 | Deterministic. Provide a single entry point, centralized credentials, quotas, and auditing. | [LiteLLM](https://github.com/BerriAI/litellm), Kong AI Gateway, Cloudflare AI Gateway, [agentgateway](https://github.com/agentgateway/agentgateway), [IBM ContextForge](https://github.com/IBM/mcp-context-forge), [Docker MCP Gateway](https://github.com/docker/mcp-gateway), [ToolHive](https://github.com/stacklok/toolhive) |
| MCP supply chain scanning | Supply chain admission control | Probabilistic. Detect known patterns. | [Snyk Agent Scan](https://github.com/snyk/agent-scan) (formerly mcp-scan), [MCP Registry](https://registry.modelcontextprotocol.io/) (preview, no code scanning). The [MCP Inspector](https://github.com/modelcontextprotocol/inspector) debugging tool can list the tools a server actually exposes but does not perform scans. |
| Execution sandboxes | Step 6 | Deterministic. Restrict what a process can access. | [Anthropic sandbox-runtime](https://github.com/anthropics/sandbox-runtime), [OpenAI Codex sandbox](https://github.com/openai/codex), [gVisor](https://gvisor.dev/), [Firecracker](https://firecracker-microvm.github.io/), [E2B](https://e2b.dev/), [Modal Sandboxes](https://modal.com/docs/guide/sandboxes), [microsandbox](https://github.com/superradcompany/microsandbox) (beta) |
| Identity and credentials | Steps 1 and 7 | Deterministic. Constrain token scope and audience. | [SPIFFE/SPIRE](https://spiffe.io/), [Keycloak](https://www.keycloak.org/), Auth0 for AI Agents, Okta, [HashiCorp Vault](https://developer.hashicorp.com/vault), 1Password |
| Observability | Session event logs | Retrospective. Support tracing and auditing. | [OpenTelemetry semantic conventions for generative AI](https://opentelemetry.io/docs/specs/semconv/gen-ai/) (in development), [Langfuse](https://github.com/langfuse/langfuse), [Arize Phoenix](https://github.com/Arize-ai/phoenix), LangSmith |
| Agent frameworks | The runtime itself (harness) | No direct guarantees. Frameworks provide hooks for tools, guardrails, human confirmation, and other controls. Guarantees depend on where controls are attached. See [13.6](../13_agent_architecture/13.6_framework_gates.md) for implementation details. | [OpenAI Agents SDK](https://github.com/openai/openai-agents-python), [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview), [LangGraph](https://github.com/langchain-ai/langgraph), [Google ADK](https://github.com/google/adk-python) |
| Evaluation and red teaming | Verification stage | Identify problems without preventing them. | See “Red Teaming and Security Assessment” above. |

## Security Frameworks and Guidelines

### Standards and Frameworks

| Name | Description | Link |
|------|------|------|
| OWASP LLM Top 10 (2026) | Top 10 LLM security risks | [OWASP](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) |
| NIST AI RMF | AI Risk Management Framework | [NIST](https://www.nist.gov/itl/ai-risk-management-framework) |
| NIST AI 600-1 (GenAI Profile) | Generative AI risk management profile | [NIST](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) |
| MITRE ATLAS | Matrix of adversarial threats to AI | [MITRE ATLAS](https://atlas.mitre.org/) |
| ISO/IEC 42001 | AI management system standard | [ISO](https://www.iso.org/standard/81230.html) |
| CycloneDX ML-BOM | Machine-readable bill of materials format for models and datasets (since version 1.5), with OWASP’s companion *Authoritative Guide to AI/ML-BOM* | [CycloneDX](https://cyclonedx.org/guides/OWASP_CycloneDX-Authoritative-Guide-to-AI-ML-BOM-en.pdf) |

### Best Practices

| Resource | Description | Link |
|------|------|------|
| Google Secure AI Framework | Google’s framework for securing AI | [Google Cloud](https://cloud.google.com/use-cases/secure-ai-framework) |
| Microsoft Responsible AI | Microsoft’s responsible AI practices | [Microsoft](https://www.microsoft.com/ai/responsible-ai) |
| Anthropic Safety | Anthropic’s safety research | [Anthropic](https://www.anthropic.com/research) |

## Learning Resources

### Online Courses

| Course | Platform | Description | Link |
|------|------|------|------|
| AI Security | Coursera | AI security fundamentals | [Coursera](https://www.coursera.org/learn/ai-security) |
| AI Learning Resources | edX | edX’s AI course catalog, a starting point for finding related courses | [edX](https://www.edx.org/learn/artificial-intelligence) |
| Prompt Engineering | DeepLearning.AI | Prompt engineering best practices | [DeepLearning.AI](https://www.deeplearning.ai/courses/chatgpt-prompt-eng) |

### Research Papers

| Topic | Representative Paper |
|------|----------|
| Safety alignment | Training language models to follow instructions with human feedback (InstructGPT) |
| Jailbreak attacks | Jailbroken: How Does LLM Safety Training Fail? |
| Prompt injection | Prompt Injection attack against LLM-integrated Applications |
| Privacy protection | Extracting Training Data from Large Language Models |

### Communities and Blogs

| Resource | Description | Link |
|------|------|------|
| LLM Security Newsletter | Regular updates on LLM security | [LLM Security Newsletter](https://llmsecurity.net/) |
| AI Safety Research | Developments in AI safety research | [Alignment Forum](https://www.alignmentforum.org/) |
| Security Blog @ OpenAI | OpenAI’s security blog | [OpenAI Safety](https://openai.com/safety/) |
| Model Context Protocol | MCP specification and security practices | [Model Context Protocol](https://modelcontextprotocol.io/specification/) |

## General Observability and Operations Infrastructure

The following infrastructure serves general purposes beyond LLMs and agents. For tools specifically designed to trace agents, see the observability row under “Agent Security Tools” above.

### Monitoring

| Tool | Function |
|------|------|
| Prometheus + Grafana | Metrics monitoring and visualization |
| ELK Stack | Log management and analysis |
| Datadog | Unified observability |

### Security Operations

| Tool | Function |
|------|------|
| Splunk | SIEM platform |
| PagerDuty | Alert management |
| JIRA | Issue tracking |

## Model and Data Security

### Model Artifact Security

| Tool | Function | Status | Link |
|------|------|------|------|
| ModelScan (Protect AI) | Scans model files for deserialization attack payloads | Actively maintained | [protectai/modelscan](https://github.com/protectai/modelscan) |
| picklescan | Scans pickle files for malicious imports | Actively maintained | [mmaitre314/picklescan](https://github.com/mmaitre314/picklescan) |
| fickling (Trail of Bits) | Decompiles pickle files, performs static analysis, and traces execution. It can hook into `pickle` to inspect files at load time. Its detection mechanisms have been bypassed multiple times. See [6.7.3](../06_data_model_attacks/6.7_malicious_model_artifacts.md). | Actively maintained, LGPL-3.0 | [trailofbits/fickling](https://github.com/trailofbits/fickling) |
| ML Guard | Security and compliance scanner for ML pipelines. It supports five scan categories: pickle, safetensors, ONNX, secrets, and CVEs. It produces SARIF output, CycloneDX SBOMs, and compliance reports. | v0.1.0, first public release, Apache 2.0 | [ml-guard/ml-guard](https://github.com/ml-guard/ml-guard) |
| model-signing (Sigstore / OpenSSF) | Generates a manifest of per-file digests for a model directory, signs it, and verifies signatures. Supports Sigstore keyless signing, traditional keys, and certificates. | 1.1.1, actively maintained | [sigstore/model-transparency](https://github.com/sigstore/model-transparency) |

### Data Security

| Tool | Function |
|------|------|
| Great Expectations | Data quality validation |
| Apache Atlas | Data governance |

## Quick Reference: Core Tools by OWASP Risk and Lifecycle Stage

The following table gives security reviewers and developers a quick reference to the OWASP Top 10 risks addressed at each stage of the development lifecycle, recommended tools, and relevant chapters.

| Development Lifecycle Stage | Key OWASP Risks Addressed | Recommended Open-Source Tools and Baselines | Typical Applications and Chapter References |
|------------------|-----------------------|-------------------------|------------------------|
| **Model training/fine-tuning** | LLM04 (Supply Chain Risks)<br>LLM05 (Data and Model Poisoning) | Great Expectations<br>ModelScan / picklescan<br>model-signing | Enforce quality checks during data cleaning, scan third-party model weights, and sign and verify model artifacts (Chapters 6 and 8). |
| **Application architecture design** | LLM03 (Excessive Agency)<br>LLM08 (Hidden Context Exposure) | OPA / Cedar / OpenFGA (policy gateway)<br>Google SAIF (framework) | Design a layered session architecture, enforce deterministic authorization for tool calls outside the model, and design human-in-the-loop (HITL) approval workflows before release (Chapters 8 and 13). |
| **Knowledge retrieval (RAG)** | LLM09 (Vector and Embedding Weaknesses)<br>LLM07 (Misinformation) | Built-in authentication, tenant isolation, and permission prefiltering in vector databases (Qdrant, Milvus, Weaviate, and others)<br>OpenSearch / Elasticsearch document-level security (DLS)<br>SafeRAG benchmark | Validate data and label its source before ingestion, filter by tenant and permissions before retrieval, and regularly test with benchmarks and adaptive attacks ([Chapter 7](../07_rag_security/README.md)). |
| **Gateway perimeter controls** | LLM01 (Prompt Injection)<br>LLM06 (Unbounded Consumption) | Meta Llama Prompt Guard 2 / Llama Guard 4<br>NeMo Guardrails | Deploy low-latency classifiers at the outermost API proxy to detect prompt injection and jailbreaks. Enforce token-based circuit breakers and rate limits (Chapters 4 and 9). |
| **Output validation and de-identification** | LLM02 (Sensitive Information Disclosure)<br>LLM10 (Improper Output Handling) | Presidio<br>Guardrails AI | Detect PII entities in both directions, mask them, and restore masked values. Require outputs to conform to a controlled schema and strictly block downstream execution ([Chapter 9](../09_io_protection/README.md)). |
| **CI/CD security gates** | LLM01 (Prompt Injection Bypasses)<br>General security regressions | promptfoo<br>Garak<br>HarmBench<br>AgentDojo | Automate adversarial evaluations before each release. Turn newly discovered vulnerabilities into mandatory integration tests that block releases on failure (Chapters 10 and 13). |

---

*Status note: The status of open-source tools, research projects, and cloud services can change at any time. Before selecting a tool, check the project’s most recent update, official announcements, and community activity.*
