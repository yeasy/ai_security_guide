## Chapter Summary

Poisoned data and backdoors alter what a model learns. Model extraction and privacy attacks exploit information exposed through queries. Malicious model files put the loader itself at risk. Each requires separate controls.

Treat fine-tuning, adapters, and model files as part of the release process. Combine source review and isolated loading with data governance, validation after each change, and monitoring during inference.

### Defense Checklist

| Attack type | Key defenses |
|----------|------------|
| Data poisoning | Data source review, anomaly detection, robust training |
| Backdoor attacks | Trusted data cleansing, backdoor scanning, monitoring |
| Model theft | Rate limiting, query monitoring, watermarking of inference behavior |
| Privacy attacks | Data masking, differential privacy, output filtering |
| Adversarial attacks | Adversarial training, evaluation of input perplexity–based detection |
| Fine-tuning/PEFT attacks | Data audits, secure fine-tuning pipelines, post–fine-tuning validation, adapter-level deployment governance |
| Malicious model artifacts | Prefer Safetensors, verify source signatures, load in a sandbox, and use additional defenses beyond pickle scanners |

### Review and Exercises

1. Create an intake checklist for an external model and its adapters. List the evidence required to establish provenance, integrity, loading isolation, and regression test results after fine-tuning.
2. Describe the access an attacker needs for poisoning, model theft, and membership inference. Explain why a single defense cannot address all three.
