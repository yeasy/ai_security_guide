## Chapter Summary

LLMs generate text probabilistically, rely on context, and may memorize training data. These properties connect the risks of incorrect output, malicious input, and exposure of sensitive information. For each application, identify the assets at risk, where inputs originate, and what harm could result.

Defense in depth and least privilege remain essential. Model-based detection can reduce the frequency of successful attacks. Controls outside the model should enforce limits on data access and actions.

### Review and Exercises

1. Choose a customer service or knowledge-based question-answering application. Identify two core assets, the input sources, the trust boundaries, and the consequences that pose the greatest risk.
2. Compare two deployments, one that only generates replies and one that can also send email. List the additional permissions, attack paths, and checks required.
