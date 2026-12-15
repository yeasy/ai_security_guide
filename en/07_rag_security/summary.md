## Chapter Summary

A user’s permission to read a document grants no authority to act on instructions it contains. Derive retrieval filters from the authenticated identity and enforce authorization before delivering content. Even authorized documents can contain poisoned data.

Evaluate ingestion, storage, retrieval, caching, and generation together. Recheck permissions on cache hits. A model-generated summary inherits the trust limitations of its sources. Report retrieval success, conditional generation success, overall attack success, and benign task utility separately. State the denominator for each metric.

### Pipeline Checklist

| Stage | Key controls |
|------|--------------|
| Ingestion | Parse in a sandbox, pin dependency versions, detect hidden text before flattening, label sources, and treat images and metadata as untrusted |
| Storage | Require vector database authentication, isolate management ports, apply least privilege to snapshots and logs, encrypt data at rest, and use separate indexes or tenant filters |
| Permissions | Authorize before delivering content, generate filters in the application, synchronize permissions, ensure chunks inherit permissions, and correct oversharing before integration |
| Retrieval | Weight sources by trustworthiness, use hybrid retrieval and corroboration across sources, set similarity thresholds, and detect anomalies |
| Generation | Treat retrieval results as untrusted, have a model instance without tools read them, label sources, and validate output |
| Verification | Test regularly with benchmarks such as SafeRAG and include adaptive attacks |

### Review and Exercises

1. List everyone who can write to the knowledge base. Check whether the system treats these authors as trusted sources simply because their documents are internal.
2. Design a revocation test using synthetic documents. First obtain a cache hit, then revoke the user’s permissions. Check whether document content still reaches the reranker, context, or logs.
3. For a poisoning evaluation, write down the denominators for retrieval success rate, conditional generation success rate, and overall attack success rate.
