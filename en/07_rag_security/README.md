# Chapter 7 RAG and Knowledge Base Security

Retrieval-augmented generation (RAG) retrieves passages from a knowledge base and sends them to a model along with the user’s question. The people who write to the knowledge base, the user who asks, and the service that acts are often different parties. Two questions therefore run through this chapter: **Is the current user allowed to read this document? Can the document’s content influence what the model does?** An authorization check can answer the first with certainty. Authorization cannot settle the second. A document the user may read can still be poisoned, and the instructions in it must never gain the authority to act.

## Learning Objectives

After reading this chapter, you should be able to:

1. Identify the attacks that threaten each stage of a RAG pipeline, from ingestion and storage through authorization, retrieval, and inclusion in the model’s context.
2. Explain why injecting just a few texts per question is enough for poisoning to succeed. Describe the costs of defenses such as isolated aggregation, filtering, offline scanning, and postincident tracing.
3. Determine whether an ingestion pipeline meets the requirements for handling untrusted input. Does parsing run in a sandbox? Does the pipeline detect hidden text before flattening the document? Does each chunk carry a source label?
4. Verify that retrieval authorization precedes content delivery. Who generates the filters? Do chunks and caches inherit permissions? Has excessive sharing already been addressed?
5. Design a RAG security evaluation. Report retrieval success rate, conditional generation success rate, overall attack success rate (ASR), and utility on normal tasks separately. Specify the denominator for each metric.

## Reading Guide

[7.1](7.1_rag_architecture.md) presents the full pipeline. [7.2](7.2_knowledge_base_poisoning.md) and [7.3](7.3_retrieval_manipulation.md) explain how attackers influence which content the system retrieves. Then examine the security boundaries at document ingestion ([7.4](7.4_ingestion_pipeline.md)), storage ([7.5](7.5_vector_database_security.md)), authorization ([7.6](7.6_retrieval_access_control.md)), and context use ([7.7](7.7_context_window_attacks.md)). Finally, use the stage-specific metrics in [7.8](7.8_rag_evaluation_best_practices.md) to pinpoint failures.

> **⚠️ Ethical Boundaries**: This chapter examines knowledge base poisoning and retrieval manipulation to help RAG developers identify and fix weaknesses in their own systems. Carrying out similar attacks against other parties’ systems without authorization violates the law and terms of service. For the full statement, see [Ethical Boundaries and Responsible Disclosure at the Beginning of Chapter 4](../04_prompt_injection/README.md).
