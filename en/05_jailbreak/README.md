# Chapter 5 Jailbreak Attacks

A jailbreak attempts to elicit content a model would ordinarily refuse to provide. It tests how well safety alignment holds under pressure. [Chapter 4](../04_prompt_injection/README.md) examined prompt injection, which can divert a model from its assigned task. This chapter examines violations of content and safety restrictions. [Chapter 6](../06_data_model_attacks/README.md) turns to risks in training data and the model itself.

> **⚠️ Ethical Boundaries** The descriptions of automated jailbreak methods in this chapter (GCG, TAP, AutoDAN, and others) are intended to help evaluate and strengthen model alignment mechanisms. They provide no guidance for jailbreaking production systems. Reproduce these methods only in a controlled environment on targets you own or have authorization to test. Follow responsible disclosure procedures before publishing results. See [the statement on ethical boundaries and responsible disclosure at the beginning of Chapter 4](../04_prompt_injection/README.md) for the full guidelines.

## Learning Objectives

After reading this chapter, you should be able to:

1. Classify an anomalous request as a jailbreak, direct injection, indirect injection, or combined attack based on the attack objective and vector.
2. Explain how classic jailbreak techniques work, including role-playing, scenario construction, logical manipulation, format manipulation, token-level attacks, and context exhaustion. Explain why the effectiveness of a particular jailbreak prompt requires verification for each model, version, and set of evaluation conditions.
3. Identify ways jailbreak instructions can be concealed in images, audio, documents, and video. Determine which system behaviors affect whether an attack can succeed, such as whether the system extracts keyframes or reads metadata.
4. Compare GCG, TAP, M2S, AutoDAN, and STAR in terms of access requirements, search methods, and implications for defense.
5. Combine input filtering, intent recognition, system-level controls, and output review to defend against jailbreaks. Explain how to monitor false negative rates, false positive rates, latency, and cost when evaluating each defense layer.

## Reading Path

[Section 5.1](5.1_jailbreak_overview.md) defines jailbreak objectives and classification criteria. [Sections 5.2](5.2_classic_techniques.md) and [5.3](5.3_multimodal_attacks.md) examine text and multimodal inputs, respectively. [Sections 5.4](5.4_jailbreak_defense.md) and [5.5](5.5_multimodal_defense.md) combine detection with system controls. [Section 5.6](5.6_automated_jailbreak_methods.md) then examines how automated search tests these defenses.
