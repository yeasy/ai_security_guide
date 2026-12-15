# Chapter 2 Fundamentals of Large Language Model Security

Causal masks, role markers, and safety alignment influence model behavior. Authorization requires separate controls. Understanding what each mechanism does helps identify where training data, inference inputs, and outputs need independent protection.

## Learning Objectives

After reading this chapter, you should be able to:

1. Explain why neither causal masks nor attention mechanisms establish security boundaries. Describe the representation mismatches and special-token risks that tokenization introduces, and identify the boundaries outside the model where defenses should operate.
2. List the main risks during pretraining and fine-tuning, including data poisoning and backdoors, privacy breaches, alignment degradation, and supply chain attacks. Map each risk to the appropriate data security controls.
3. Describe how the system processes an inference request. Identify risks in prompt construction, tokenization, output generation, and resource consumption, as well as the protective layers in an inference security architecture.
4. Compare SFT, RLHF, DPO, ORPO, Constitutional AI, and RLAIF. Explain why alignment is a probabilistic defense and cannot be presented as a security guarantee.
5. Identify what to check when deploying reasoning models. Determine what reasoning content the platform exposes, how it controls reasoning budgets and handles failures, and which risks software wrappers cannot eliminate when teams deploy open-weight models locally.

## Reading Path

Start with [2.1](2.1_architecture_boundary.md) to distinguish model architecture from security boundaries. Then trace the training ([2.2](2.2_training_security.md)) and inference ([2.3](2.3_inference_security.md)) processes to locate risks. [2.4](2.4_alignment_intro.md) explains how alignment changes model behavior and where its limits lie. [2.5](2.5_reasoning_model_security.md) applies these concepts to reasoning content, reasoning budgets, and open-weight deployments.
