## Chapter Summary

Jailbreak evaluations test whether a model refuses unsafe requests as intended. A result for one input channel does not establish performance on another. Assess text, multimodal combinations, and automated evaluations separately.

Combine input processing, model-based detection, access controls, and output review. Track false negatives, false positives, latency, and cost together. Authorized teams can automate recurring evaluations. Reports must state what the evaluator could access, the search budget, and the criteria used to judge outcomes.

### Review and Exercises

1. Design two authorized evaluations for the same content restriction, one using text alone and the other combining text and images. Specify the input processing conditions, search budget, and success criteria for each.
2. Suppose a new classifier reduces false negatives but increases erroneous refusals of legitimate requests. List the metrics to compare and the rollback criteria to establish before deployment.
