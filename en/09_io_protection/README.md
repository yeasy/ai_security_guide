# Chapter 9 Securing Inputs and Outputs

Validate input format and content before sending data to the model. Review responses, redact sensitive information, and restrict downstream use before releasing them. Enforce retrieval and tool permissions independently to keep unauthorized data out of the model’s context.

## Learning Objectives

After reading this chapter, you should be able to:

1. Describe the sequence of input validation steps (format validation, length checks, encoding normalization, and content inspection) and explain why normalization must precede keyword detection.
2. Distinguish the roles of keyword detection, semantic analysis, and guard models. Explain why each can only reduce attack frequency and cannot replace deterministic controls.
3. Design an output review process that escalates from lower-cost to higher-cost checks, and identify data exfiltration through rendering channels such as Markdown images and links.
4. Determine where to protect sensitive information by choosing among input redaction, output filtering, and access control and tenant isolation during retrieval.
5. Explain the principles and limitations of text watermarking (KGW, SynthID Text), C2PA content provenance, and cascaded classifiers.

## Reading Path

Follow a request through input validation ([9.1](9.1_input_validation.md)) and output review ([9.2](9.2_output_moderation.md)). Then use [9.3](9.3_sensitive_data.md) to determine whether sensitive data should have entered the processing pipeline in the first place. [9.4](9.4_watermarking_detection.md) discusses how to identify generated content and trace its origins. [9.5](9.5_constitutional_classifiers.md) examines the detection capabilities and costs of cascaded classifiers.
