# Chapter 6 Attacks on Data and Models

Training data and model weights are core assets of a large language model (LLM) system. [Chapter 5](../05_jailbreak/README.md) examined jailbreaks at inference time. This chapter covers risks that can persist from training through deployment, including poisoned data, compromised weights and adapters, privacy leaks, and unsafe model files. [Chapter 7](../07_rag_security/README.md) examines poisoning in RAG knowledge bases.

> **Scope and ethics** — These examples help defenders identify threats and design controls for data review, training, detection, and monitoring. Limit testing to authorized models and datasets. See [Ethical Boundaries and Responsible Disclosure in Chapter 4](../04_prompt_injection/README.md).

## Learning Objectives

By the end of this chapter, readers should be able to do the following.

1. Distinguish three types of poisoning: availability attacks, targeted attacks, and backdoor attacks. Explain why the intuition that “larger models and more data require a higher proportion of poisoned samples” does not hold. Describe types of backdoor triggers and approaches to detection.
2. Describe API query–based model theft and malicious distillation. Explain how fine-tuning, quantization, distillation, and pruning can damage model watermarks.
3. Distinguish membership inference from training data extraction. Explain the requirements for member and nonmember comparison groups in membership inference evaluations and the scope of differential privacy guarantees.
4. Compare the GCG and AutoDAN approaches to adversarial attacks. Explain why certified robustness is difficult to achieve in open-ended text generation.
5. Identify risks introduced by fine-tuning and parameter-efficient fine-tuning (PEFT), including alignment degradation, fine-tuning data poisoning, adapter imitation, and privacy risks. Recognize the risk of code execution when loading model files in formats such as pickle. List the key controls for secure fine-tuning pipelines and safe model loading.

## Reading Paths

Choose a starting point based on the assets an attacker can access. If the attacker can write to training data, start with poisoning and backdoors ([6.1](6.1_data_poisoning.md), [6.2](6.2_backdoor_attacks.md)). If the attacker can query the model, start with model theft and privacy attacks ([6.3](6.3_model_extraction.md), [6.4](6.4_privacy_attacks.md)). For risks involving inference inputs, fine-tuning adapters, and model files, see [6.5](6.5_adversarial_robustness.md), [6.6](6.6_finetuning_peft_security.md), and [6.7](6.7_malicious_model_artifacts.md), respectively.
