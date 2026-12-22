## Chapter Summary

**“The user may read it” and “the content can be trusted” are separate questions. Authorization before content delivery settles the first. Detection only reduces risk for the second, so the actions that retrieved content can trigger must be limited.**

- A few injected texts per target question are enough for poisoning to succeed, and every existing defense has a clear cost or a limited scope (7.2, 7.3).
- Vulnerabilities and default settings in parsers and vector databases are part of the attack surface. Isolate these components to the standard required for untrusted input (7.4, 7.5).
- Authorize before delivering content, derive filters in the application from the authenticated identity, and recheck permissions on cache hits. If source permissions are too broad, a correct filter still returns the wrong result (7.5, 7.6).
- Retrieved content may carry instructions, or it may simply offer false evidence. The path from the vector database to the model needs the same integrity protection as storage (7.7).
- Report retrieval success, conditional generation success, overall attack success, and normal task utility separately, and state each denominator (7.8).

### Pipeline Checklist

| Stage | Key controls |
|------|--------------|
| Ingestion | Restrict who can write, parse in a sandbox, pin dependency versions, detect hidden text before flattening, label sources, and treat images and metadata as untrusted |
| Storage | Require vector database authentication, isolate management ports, apply least privilege to snapshots and logs, encrypt data at rest, and use separate indexes or tenant filters |
| Permissions | Authorize before delivering content, generate filters in the application, synchronize permissions, ensure chunks inherit permissions, and correct oversharing before integration |
| Retrieval | Weight sources by trustworthiness, use hybrid retrieval and corroboration across sources, set similarity thresholds, and detect anomalies |
| Generation | Treat retrieval results as untrusted, have a model instance without tools read them, and validate output |
| Verification | Test regularly with benchmarks such as SafeRAG and include adaptive attacks |

### Review and Exercises

1. List everyone who can write to the knowledge base. Check whether the system treats these authors as trusted sources simply because their documents are internal.
2. Design a revocation test using synthetic documents. First obtain a cache hit, then revoke the user’s permissions. Check whether document content still reaches the reranker, context, or logs.
3. For a poisoning evaluation, write down the denominators for retrieval success rate, conditional generation success rate, and overall attack success rate.
