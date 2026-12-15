# AI Security Guide

How to assess risks in large language models and agents, design access controls, isolate components, and verify that execution stays within authorized limits.

**[Read online](https://baohua.ai/books/ai_security_guide/en/)** · [Chinese edition](https://baohua.ai/books/ai_security_guide/) · [GitBook (Chinese)](https://yeasy.gitbook.io/ai_security_guide/di-yi-bu-fen-ji-chu-pian/01_intro)

[Contents on GitHub](https://github.com/yeasy/ai_security_guide/blob/main/en/SUMMARY.md?plain=0) · [PDF releases (Chinese)](https://github.com/yeasy/ai_security_guide/releases/latest) · [Preview PDF (Chinese)](https://github.com/yeasy/ai_security_guide/releases/tag/preview-pdf)

<img src="../_images/cover.jpg" width="210" alt="AI Security Guide cover">

## About This Book

This book examines threats to large language models and agents, how to defend against them, and how to test those defenses. An email assistant, for example, reads a message, selects a document, and requests permission to send it. Which parameters can the incoming message influence? Who may read the document? Who approves sending it? If the first attempt times out, could a retry send the document twice?

Two questions guide the analysis. Can alignment and detection reduce the likelihood of unsafe model output? If the model makes a mistake, can the system still prevent unauthorized access, transmission, or execution? The second question depends on authorization, isolation, and checks outside the model. Each control has specific conditions under which it works and paths it leaves unprotected.

## Where to Start

- **New to language model security** · Start with [Chapter 1](01_intro/README.md). Draw a data flow diagram for an application and mark input sources, sensitive resources, and execution privileges.
- **Hardening a language model application** · Start with [Security Architecture Design](08_architecture/README.md). If the application uses a knowledge base, focus on [Access Control at Retrieval Time](07_rag_security/7.6_retrieval_access_control.md). Check whether documents the user lacks permission to access can enter the model’s context.
- **Developing an agent that calls tools** · Read [How Agents Call Tools](11_agent_foundations/11.1_agent_implementation.md), then the [Email and Document Assistant Case Study](14_agent_practice/14.1_case_study.md). Trace a single tool call and check the identity, arguments, approval, and execution result.
- **Responsible for security governance and delivery** · Consult the [Practical Guide to Compliance](15_governance/15.4_compliance_operational.md). Use the [templates in Appendix E](16_appendix/E_compliance_templates.md) to document engineering controls, owners, evidence of acceptance, and conditions for review.

<details>

<summary>Full learning path and prerequisites</summary>

The engineering exercises require a basic understanding of Python, HTTP, identity and access management, and logging. Model training and attack search also require a grounding in probability and statistics, linear algebra, and gradients.

| Learning objective | Reading order | Exercise |
|----------|----------|--------------|
| Build a foundation | Chapters 1–3 | Draw a data flow diagram for an application and mark input sources, sensitive resources, and execution privileges |
| Analyze attacks | Chapters 4–7 | Analyze synthetic test cases and explain how untrusted input affects model output or system actions |
| Implement and verify defenses | Chapters 8–10 | Implement controls and separately measure performance on legitimate tasks, refusal behavior, failure paths, and operational metrics |
| Design agent systems | Chapters 11–14 | Trace a single tool call and check identity, arguments, credentials, approval, execution, and state updates |
| Manage governance and delivery | Chapter 15 | Map applicable requirements to owners, engineering controls, evidence, and conditions for review |

See the [appendices](16_appendix/README.md) for research comparisons, complete policy implementations, and governance templates.

</details>

## Companion Labs

The labs use the Python standard library and fixed synthetic data. They pair legitimate requests with test cases in which controls fail.

- [Email and Document Assistant](examples/mail_assistant/README.md) · Check document read permissions, approval to send, and status queries after a timeout.
- [Trusted Budget State](examples/payment_budget/README.md) · Verify how the system reserves and settles funds when requests run concurrently, submissions repeat, or execution outcomes are unknown.
- [RAG Traces and Authorization](examples/rag_trace/README.md) · Compare retrieval candidates with the context the model actually receives. Check access controls, permission revocation, and caching.

<details>

<summary>Commands and related chapters</summary>

Run the corresponding command from the root of the book’s [GitHub repository](https://github.com/yeasy/ai_security_guide).

```bash
python3 examples/mail_assistant/lab.py
python3 examples/payment_budget/ledger.py
python3 examples/rag_trace/lab.py
```

| Lab | Related chapters |
|------|----------|
| Email and Document Assistant | [Architectural Defenses](13_agent_architecture/13.2_architectural_defenses.md), [Email and Document Assistant](14_agent_practice/14.1_case_study.md), [Agent Security Overview](14_agent_practice/14.2_security_panorama.md) |
| Trusted Budget State | [Authorization Credentials and Trusted Budgets](14_agent_practice/14.5_payment_security.md), [Agent Identity and Delegated Authorization](13_agent_architecture/13.4_agent_identity.md), [Security in Multi-Agent Systems](12_agent_attack_surface/12.7_multi_agent_security.md) |
| RAG Traces and Authorization | [Vector Database and Embedding Security](07_rag_security/7.5_vector_database_security.md), [Access Control at Retrieval Time](07_rag_security/7.6_retrieval_access_control.md), [Evaluation and Best Practices](07_rag_security/7.8_rag_evaluation_best_practices.md) |

The labs verify the behavior of local simulations. Attack success rates against real models, operating system sandboxes, and production payment systems each require separate acceptance testing. See each lab’s instructions for the exact scope.

</details>

## Further Reading

- [Language Model Internals and Architecture](https://yeasy.gitbook.io/llm_internals/) · Understand training, inference, and model behavior.
- [The Definitive Guide to Context Engineering for Language Models](https://yeasy.gitbook.io/context_engineering_guide/) · Understand retrieval, context construction, and evaluation.
- [The Definitive Guide to Agentic AI](https://yeasy.gitbook.io/agentic_ai_guide/) · Understand agent architecture, tool calls, and collaboration.

<details>

<summary>More books in the series</summary>

- [AI for Beginners](https://yeasy.gitbook.io/ai_beginner_guide/)
- [A Guide to Prompt Engineering for Language Models](https://yeasy.gitbook.io/prompt_engineering_guide/)
- [Claude Technical Guide](https://yeasy.gitbook.io/claude_guide/)
- [Mastering OpenClaw](https://yeasy.gitbook.io/openclaw_guide/)
- [A Guide to Harness Engineering for Agents](https://yeasy.gitbook.io/harness_engineering_guide/)

</details>

## Feedback and Contributions

Report errors or suggest improvements through [GitHub Issues](https://github.com/yeasy/ai_security_guide/issues).

## License

This book is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

You may share and adapt the material provided you give credit, use it only for noncommercial purposes, and distribute adaptations under the same license.
