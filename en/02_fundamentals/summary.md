## Chapter Summary

Causal masks, attention, and role markers cannot replace authorization checks. Training requires controls over data provenance, privacy, and model artifacts. Inference requires limits on context, downstream use of outputs, and resource consumption.

Alignment changes which responses the model favors. It may still accept unsafe requests or reject legitimate ones. For reasoning models, check what reasoning content users can see, how the system enforces budgets, and how it handles failures. For open-weight deployments, also determine who can modify templates, weights, and safety wrappers and under what conditions.

### Review and Exercises

1. Diagram the flow from a user request to the point where a downstream system uses the output. At each stage—role marking, model invocation, and tool execution—identify which elements serve only to format data and which enforce authorization.
2. For a fine-tuned model release, list the evidence documenting data sources, privacy measures, model artifact verification, and alignment regression testing.
3. Specify how to handle failures and define acceptance criteria for two cases: the reasoning budget is exhausted, and reasoning content is unavailable for inspection.
