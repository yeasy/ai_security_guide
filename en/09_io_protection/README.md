# Chapter 9 Securing Inputs and Outputs

Check the format, length, and content of input before it reaches the model. Before delivering output, review it, mask sensitive information, and restrict how downstream systems use it. Checks at both ends miss some problems and must work together with retrieval authorization and tool permissions. Do not hand unauthorized data to the model and count on output filtering to fix it.

## Learning Objectives

After reading this chapter, you should be able to:

1. Arrange input validation in the right order, and design an output process that reviews content before releasing it, including streamed output and rendering channels.
2. Decide where to protect sensitive information: input masking, access control during retrieval, or output filtering.
3. Explain what evidence guard models, cascaded classifiers, text watermarks, and C2PA content provenance can provide, and what they cannot guarantee.

## Reading Path

Follow a request through input validation ([9.1](9.1_input_validation.md)) and output review ([9.2](9.2_output_moderation.md)). Then use [9.3](9.3_sensitive_data.md) to determine whether sensitive data should have entered the processing pipeline in the first place. [9.4](9.4_watermarking_detection.md) discusses how to identify generated content and trace its origins. [9.5](9.5_constitutional_classifiers.md) examines the detection capabilities and costs of cascaded classifiers.
