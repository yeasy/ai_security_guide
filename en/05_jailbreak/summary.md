## Chapter Summary

**A jailbreak bypasses a model’s refusal behavior. Detection only lowers the success rate; permissions and review outside the model limit the consequences.**

- The attack objective separates jailbreaks from prompt injection. Whether the input arrives directly or indirectly describes only the vector. One attack can combine both.
- Whether a jailbreak prompt works depends on the model, its version, and the evaluation conditions. Results for one language or modality do not carry over to another.
- Input filtering, model-side detection, access controls, and output review each have blind spots. Deploy them together, and track false negatives, false positives, latency, and cost together.
- Authorized teams can use automated attack methods for recurring evaluations. Reports must state the evaluator’s access, the search budget, and the success criteria.

### Review and Exercises

1. Design two authorized evaluations for the same content restriction, one using text alone and the other combining text and images. Specify the input processing conditions, search budget, and success criteria for each.
2. Suppose a new classifier reduces false negatives but increases erroneous refusals of legitimate requests. List the metrics to compare and the rollback criteria to establish before deployment.
