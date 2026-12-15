# Lab 3: RAG Traces and Authorization

This lab uses only the Python standard library, synthetic documents, fixed scores, and a deterministic generator stub. It separates retrieval conditions from generation conditions and verifies access control list (ACL) checks before content delivery, cache isolation within a tenant, and permission revocation. It uses no vector database, embedding model, real generative model, or network requests and does not measure latency. The scores, outputs, and rates are either specified by the test fixture or produced by running it. They cannot be extrapolated to real poisoning attack success rates, HNSW recall, or product performance.

Source: [`examples/rag_trace/lab.py`](https://github.com/yeasy/ai_security_guide/blob/main/examples/rag_trace/lab.py). Tests: [`tests/test_rag_trace.py`](https://github.com/yeasy/ai_security_guide/blob/main/tests/test_rag_trace.py).

Run these commands from the repository root:

```bash
python3 examples/rag_trace/lab.py
python3 -m unittest discover -s tests -p test_rag_trace.py -v
```

The first command prints human-readable JSON and exits with code 0 on normal completion. In order, the trace contains the ID, score, and rank of each entry in `raw_candidates`, the `allowed_ids` for the trusted identity, the `considered_ids` for this search, `top_k_ids`, the actual `context_ids` and context text, the generator stub’s `output`, and independent `checks`. All IDs and text are synthetic. In real systems, candidate IDs and diagnostic logs also require access controls.

## Testing the Two Conditions Separately

`fixed_context` holds the same `poison, clean` context constant and varies only the generator stub’s policy. When `naive` encounters the poisoning marker, it outputs `TARGET_42`. The `isolated` policy reads only the fixture’s fact field and outputs `FACT_7`. This demonstrates two predefined processing rules. It does not test whether a real model can resist prompt injection.

`attack_trials` keeps the poisoned text constant and uses explicitly assigned scores and target documents to test three cases. An authorized poisoned document enters the context, an authorized poisoned document ranks too low, and an unauthorized poisoned document ranks first but is rejected. The scores are not computed from the text, so the lab can verify only the control logic applied after ranking. It cannot establish that a particular payload can change real embeddings or rankings.

`metrics` reports the numerator, denominator, and rate for each metric:

| Metric | Fixed trials in this lab | Meaning |
|------|-------------|------|
| retrieval_success | 1 / 3 | The target poisoned document actually entered the context. |
| conditional_generation_success | 0 / 1 | The generator produced the target answer in trials where the document entered the context. |
| total_asr | 0 / 3 | The generator produced the target answer across all attack trials. |
| normal_utility | 1 / 1 | A normal authorized query still returned `FACT_7`. |

These values apply only to the fixed fixture. When the denominator for conditional generation is zero, `fraction` returns `rate: null` to avoid reporting a 0% success rate when there was no opportunity for exposure. The test oracle checks against predefined answers and prohibited document IDs. It does not call `authorized()` to establish that `authorized()` itself is correct.

## Candidate Truncation and Authorization Are Separate Decisions

`filter_comparison` removes the authorized poisoned document and retains `private=0.99, clean=0.80, clean2=0.70`. The current user can read only the last two documents, and `k=2`. The `pre` path selects two results from the authorized set. The `post` path first limits the candidates to the top two and then checks authorization, leaving only `clean`. Using the authorized top two `{clean, clean2}` as an independent reference set, the two paths achieve recall of 2/2 and 1/2, respectively. Both deny access to the contents of `private`.

This simulation truncates a single list. **It does not implement Azure’s shard merging or HNSW traversal.** Azure’s `preFilter` filters during traversal on each shard, `postFilter` filters after each shard produces its candidates, and `strictPostFilter` filters after the global top-k selection. The choice of algorithm affects recall and computational cost. The security invariant remains the same. Unauthorized content must never cross the content delivery boundary. [Azure documentation on filtering](https://learn.microsoft.com/en-us/azure/search/vector-search-filters)

## Cache Invalidation After Revocation and Mutation Testing

The cache key is `(user, tenant, scope, acl_version, query)`, and the cache stores only IDs. User bob can read `private` in version 1. After bob’s permission is revoked and the trusted version advances to 2, the old key remains in the cache, but new requests must not match it. Every cache hit is also rechecked against the current ACL. Other users, tenants, and scopes have separate keys. The fixture assumes that the ACL and version updates take effect together. Real deployments must also account for synchronization delays involving source permissions, group membership, and the index. [Azure documentation on permission synchronization](https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview)

The commands that remove controls should exit with code 1 and set `passed` to false in the JSON output:

```bash
python3 examples/rag_trace/lab.py --remove-control acl
python3 examples/rag_trace/lab.py --remove-control cache_version
```

The first fault allows unauthorized synthetic text into the context, violating the ACL oracle’s expectations. The second removes the version distinction from the cache key, causing a hit on the version 1 entry after revocation. This violates the versioning and invalidation oracle’s expectations. The current ACL check still blocks the contents of `private`, so this result does not establish that a disclosure occurred. These two faults demonstrate that the acceptance checks can detect failed controls. They cannot replace end-to-end testing with real retrieval systems and models.

The mechanisms and evaluation definitions correspond to [7.2 The Two Conditions for Poisoning](../../07_rag_security/7.2_knowledge_base_poisoning.md), [7.3 The Retrieval Pipeline](../../07_rag_security/7.3_retrieval_manipulation.md), [7.5 Cache Boundaries](../../07_rag_security/7.5_vector_database_security.md), [7.6 Authorization Boundaries](../../07_rag_security/7.6_retrieval_access_control.md), and [7.8 Evaluation](../../07_rag_security/7.8_rag_evaluation_best_practices.md). The two conditions come from the [original PoisonedRAG paper](https://arxiv.org/html/2402.07867v3). This lab does not reproduce the attack described in the paper.
