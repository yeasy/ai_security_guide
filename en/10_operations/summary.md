## Chapter Summary

Security operations connect logging, alerting, incident response, and regression testing. Keep enough evidence to trace each decision while limiting access to raw data and how long it is retained. Define baselines, priorities, and owners for alerts.

Contain incidents through isolation or rollback, then turn confirmed failures into regression tests. A red team exercise can expose a weakness, but a clean result cannot establish that the system is secure. Define metrics and evaluation criteria before setting release thresholds. Handle individual policy refusals separately from service outages.

### Review and Exercises

1. Use a synthetic incident to rehearse the sequence “detect anomalous outbound activity → suspend permissions → preserve evidence → roll back → replay to verify.” Assign an owner to each step and specify what evidence will demonstrate completion.
2. Simulate a security policy denying a single request and a prolonged model service outage. Check whether the two scenarios trigger fallbacks of different scopes.
3. For one security gate, specify which samples count toward the denominator, the attack budget, the success criteria, and the threshold that blocks release.
