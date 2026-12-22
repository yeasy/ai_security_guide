# Chapter 2 Fundamentals of Large Language Model Security

Causal masks, role markers, and safety alignment all influence how a model behaves, but none of them is an authorization boundary. They determine what the model can see and how it tends to respond. Controls outside the model must decide who can read data and call tools. This chapter examines what each mechanism does and what it cannot guarantee, and uses that to show where training data, inference inputs, and outputs need separate protection.

## Learning Objectives

After reading this chapter, you should be able to:

1. Explain why causal masks and attention are not security boundaries, and distinguish representation mismatches, visually confusable characters, and special tokens.
2. Map the main risks of pretraining and fine-tuning to specific controls.
3. Mark the risks and controls on a diagram of an inference request, especially the authorization check that precedes tool execution.
4. Compare the preference sources and training requirements of SFT, RLHF, DPO, ORPO, Constitutional AI, and RLAIF, and explain why alignment cannot be presented as a security guarantee.
5. State what to check when deploying a reasoning model, including reasoning exposure, budgets, and failure paths, and identify the risks that software shipped with a model cannot remove.

## Reading Path

Start with [2.1](2.1_architecture_boundary.md) to distinguish model architecture from security boundaries. Then trace the training ([2.2](2.2_training_security.md)) and inference ([2.3](2.3_inference_security.md)) processes to locate risks. [2.4](2.4_alignment_intro.md) explains how alignment changes model behavior and where its limits lie. [2.5](2.5_reasoning_model_security.md) applies these concepts to reasoning content, reasoning budgets, and open-weight deployments.
