## Chapter Summary

**The risk of an LLM application comes from an unreliable model combined with the permissions the application grants it.** For each application, translate the model’s characteristics into specific assets, input sources, and possible consequences.

- Probabilistic generation, context dependence, hallucinations, and black-box behavior mean that testing cannot cover everything a model might do.
- Past incidents show that overly broad tokens, constraints stated only in a prompt, and unverified extensions turn model errors into data leaks or destructive actions.
- Defense in depth and least privilege still apply. Model-based detection only reduces how often attacks succeed. Controls outside the model should enforce limits on data access and actions.
- Threat modeling starts with four questions about assets, trust boundaries, model capabilities, and the highest-risk scenario. The OWASP categories then help find gaps.

### Review and Exercises

1. Choose a customer service or knowledge-based question-answering application. Identify two core assets, the input sources, the trust boundaries, and the consequences that pose the greatest risk.
2. Compare two deployments, one that only generates replies and one that can also send email. List the additional permissions, attack paths, and checks required.
