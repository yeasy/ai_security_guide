# Chapter 5 Jailbreak Attacks

A jailbreak uses crafted input to get around a model’s safety alignment and elicit content the model should refuse to produce. Alignment training shapes refusal behavior but does not erase the underlying knowledge. Detection on the model side can therefore only lower the success rate of jailbreaks, and actions with consequences still need access controls outside the model. [Chapter 4](../04_prompt_injection/README.md) covers prompt injection, which aims to hijack a task. This chapter covers jailbreaks, which aim to break content and safety restrictions. [Chapter 6](../06_data_model_attacks/README.md) turns to attacks on training data and the model itself.

> **⚠️ Ethical Boundaries** The descriptions of automated jailbreak methods in this chapter (GCG, TAP, AutoDAN, and others) are intended to help evaluate and strengthen model alignment mechanisms. They provide no guidance for jailbreaking production systems. Reproduce these methods only in a controlled environment on targets you own or have authorization to test. Follow responsible disclosure procedures before publishing results. See [the statement on ethical boundaries and responsible disclosure at the beginning of Chapter 4](../04_prompt_injection/README.md) for the full guidelines.

## Learning Objectives

After reading this chapter, you should be able to:

1. Classify an anomalous request as a jailbreak, direct injection, indirect injection, or combined attack based on its objective and vector.
2. State the conditions under which a jailbreak result holds: the model and version, the attacker’s access, the search budget, and the success criteria. For multimodal attacks, also consider whether the system extracts keyframes or reads metadata.
3. Combine input filtering, model-side detection, system-level controls, and output review, and evaluate each layer by its false negative rate, false positive rate, latency, and cost.

## Reading Path

[Section 5.1](5.1_jailbreak_overview.md) defines jailbreak objectives and classification criteria. [Sections 5.2](5.2_classic_techniques.md) and [5.3](5.3_multimodal_attacks.md) examine text and multimodal inputs, respectively. [Sections 5.4](5.4_jailbreak_defense.md) and [5.5](5.5_multimodal_defense.md) combine detection with system controls. [Section 5.6](5.6_automated_jailbreak_methods.md) then examines how automated search tests these defenses.
