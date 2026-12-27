# Chapter 6 Attacks on Data and Models

[Chapter 5](../05_jailbreak/README.md) examined jailbreaks, which use inputs to bypass alignment at inference time. This chapter turns to risks in training data, model weights, fine-tuning, and model files that can spread with the model. In the pretraining experiment described in Section 6.1, 250 malicious documents were enough to make a 13B-parameter model produce gibberish when it encountered a particular phrase. Loading a malicious model file can also cause a program to execute arbitrary code. [Chapter 7](../07_rag_security/README.md) extends data poisoning to RAG knowledge bases.

One judgment runs through the chapter: **a model that passes routine evaluation has not been proved free of poisoning or backdoors, and a file that passes a scan has not been proved safe to load.** Detection only improves the odds of finding a problem. The dependable controls are verifying sources, restricting writes, isolating loading, and reevaluating after every change.

> **Scope and ethics** — These examples help defenders identify threats and design controls for data review, training, detection, and monitoring. Limit testing to authorized models and datasets. See [Ethical Boundaries and Responsible Disclosure in Chapter 4](../04_prompt_injection/README.md).

## Learning Objectives

By the end of this chapter, readers should be able to do the following.

1. Distinguish availability, targeted, and backdoor poisoning, and explain why more training data does not force an attacker to add proportionally more poisoned examples.
2. Explain why neither safety fine-tuning nor a clean test set can rule out a backdoor.
3. Design a credible controlled experiment for membership inference, and state the unit of protection and the scope of a differential privacy guarantee.
4. Explain why fine-tuning weakens existing safety alignment, and list the evidence required to release a fine-tuned model or adapter.
5. Judge whether a loading method could execute code, and explain which problem scanners, Safetensors, and model signing each solve.

## Reading Paths

Choose a starting point based on the assets an attacker can access. If the attacker can write to training data, start with poisoning and backdoors ([6.1](6.1_data_poisoning.md), [6.2](6.2_backdoor_attacks.md)). If the attacker can query the model, start with model theft and privacy attacks ([6.3](6.3_model_extraction.md), [6.4](6.4_privacy_attacks.md)). For risks involving inference inputs, fine-tuning adapters, and model files, see [6.5](6.5_adversarial_robustness.md), [6.6](6.6_finetuning_peft_security.md), and [6.7](6.7_malicious_model_artifacts.md), respectively.
