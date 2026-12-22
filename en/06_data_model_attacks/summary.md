## Chapter Summary

**Treat training data, weights, adapters, and model files as untrusted external input. Evaluation and scanning only improve the odds of finding a problem. Source controls, isolated loading, and retesting after changes are what justify a release.**

- At the scales tested so far, the number of examples needed to implant a backdoor is roughly constant and does not grow in proportion to the training data (6.1).
- A backdoored model behaves normally without the trigger, and alignment training may not remove the backdoor (6.2).
- Rate limits, anomaly detection, and watermarks only raise the cost of model extraction or support later tracing. Once weights are public, they cannot be recalled (6.3).
- Membership inference on large models often barely beats random guessing, whereas training data extraction has been demonstrated on a production model. A differential privacy guarantee is limited to the stated unit of protection and training mechanism (6.4).
- Adversarial robustness must be evaluated with attacks searched anew against the defense. Blocking old examples does not count (6.5).
- Fine-tuning can break alignment, even on benign data. Reevaluate a fine-tuned model as a new model (6.6).
- Loading pickle-based model files can execute code. Prefer Safetensors, and treat scanners as only one layer (6.7).

### Defense Checklist

| Attack type | Limits the attack’s conditions or impact | Improves the odds of detection |
|----------|--------------------|--------------|
| Data poisoning and backdoors | Source verification, write access control, differentially private training | Anomaly detection, trigger inversion, activation clustering |
| Model theft | Query budgets, no per-token probabilities in responses | Query anomaly detection, watermarks |
| Privacy attacks | Data masking and deduplication, differentially private training | PII detection in outputs, canary extraction tests |
| Adversarial attacks | Limits on the actions model output can trigger | Adversarial training, input sanitization, perplexity-based detection |
| Fine-tuning and adapters | Release manifests with digest checks, blocking on failed evaluations | Data audits, comparison with the base model |
| Malicious model artifacts | Safetensors, `weights_only=True`, signature verification, sandboxed loading | Pickle scanning |

### Review and Exercises

1. Create an intake checklist for an external model and its adapters. List the evidence required for provenance, integrity, loading isolation, and regression results after fine-tuning, and note what each piece of evidence cannot prove.
2. Describe the access an attacker needs for poisoning, model theft, and membership inference. Explain why a single defense cannot address all three.
