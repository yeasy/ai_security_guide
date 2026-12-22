## Chapter Summary

**Input and output checks only reduce how often risks materialize. Retrieval authorization and tool permissions decide whether data can enter the context and whether a tool can run.**

- Normalize before inspecting content, and check length both before and after normalization. Input that matches no rule is not necessarily safe.
- Review output before releasing it. Streamed fragments cannot be recalled, and Markdown images trigger requests automatically when rendered.
- Protect sensitive data mainly through input masking and access control during retrieval. Output filtering only makes up for what they miss.
- Watermarks and signed provenance offer clues about origin but do not prove that content is true. Finding neither does not prove that a person created it.
- Cascaded classifiers can lower both cost and false refusals, but they remain a probabilistic defense. Published figures hold only under the conditions of their tests.

### Minimum Defenses

Preventing leaks of system prompts and internal data requires at least four measures:

1. Keep secrets out of the context. System prompts should contain no keys, internal URLs, database schemas, or verbatim policy text. Enforce permissions outside the model.
2. Treat external content as untrusted by default. Label RAG documents and tool results with their sources, and limit the actions they can trigger.
3. Mask and block output. Detect system prompt fragments, personal information, and keys, then replace or block them.
4. Give tools the least privilege they need. Define an allowlist for each tool, and require human approval for high-risk actions.

### Review and Exercises

1. Inspect a response interface that supports Markdown images. When the model generates an external URL containing synthetic data, which component can block it before the request goes out?
2. Write out the processing sequence for an input that contains encoded text. Test for false refusals using benign multilingual samples.
3. Compare false negatives, false positives, latency, and cost before and after adding a model review step. Define the criteria for deploying the change.
