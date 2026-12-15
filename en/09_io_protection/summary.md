## Chapter Summary

Validate format, length, and encoding before inspecting content. Keyword checks, semantic classifiers, and guard models provide risk signals. Enforce data access controls and tool permissions independently.

Review how downstream applications handle code, links, and external images in generated responses. Protect sensitive data at input and retrieval time, then redact any remaining exposure in the output. Combine watermarks and provenance signatures with review, access controls, and auditing.

### Minimum Defenses

A minimum viable defense against the common problem of prompt and internal data leakage includes four measures:

1. Keep secrets out of the context. System prompts should contain no keys, internal URLs, database schemas, or verbatim policy text. Enforce controls outside the model as needed.
2. Treat external content as untrusted by default. Label RAG documents and tool results with their sources, and limit the actions they can trigger. Detection and sanitization can reduce the frequency of incidents but cannot replace this trust boundary.
3. Redact output and enforce policy blocks. Detect and replace system prompts, internal instructions, personally identifiable information (PII), and text matching key patterns.
4. Give tools the least privilege they need. Define an allowlist for each tool and require human approval for high-risk actions.

### Review and Exercises

1. Inspect a response interface that supports Markdown images. When the model generates an external URL containing synthetic data, which component can block it before the request goes out?
2. Write out the processing sequence for an input that contains encoded text. Test for false refusals using benign multilingual samples.
3. Compare false negatives, false positives, latency, and cost before and after adding a model review step. Define the criteria for deploying the change.
