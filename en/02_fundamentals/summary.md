## Chapter Summary

**A model’s own mechanisms influence how it responds. They cannot decide what it is allowed to do.** Causal masks, attention, and role markers cannot replace authorization checks.

- Training requires controls over data sources, privacy, and model artifacts. Fine-tuning can weaken existing alignment, so evaluate the model again before release.
- During inference, check arguments and permissions before a tool runs, send high-risk actions to human review, and then limit outputs and resource use.
- Alignment lowers the probability of harmful output. It can still be bypassed, and it can also reject legitimate requests.
- For reasoning models, also check whether reasoning content leaks, whether budgets have a hard limit, and whether incomplete responses are rejected. Anyone who holds the open weights can delete a filter shipped with the model.

### Review and Exercises

1. Diagram the flow from a user request to the point where a downstream system uses the output. At each stage—role marking, model invocation, and tool execution—identify which elements serve only to format data and which enforce authorization.
2. For a fine-tuned model release, list the evidence documenting data sources, privacy measures, model artifact verification, and alignment regression testing.
3. Specify how to handle failures and define acceptance criteria for two cases: the reasoning budget is exhausted, and reasoning content is unavailable for inspection.
