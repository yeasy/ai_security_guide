## Chapter Summary

**Security operations must make every anomaly traceable, handle it, and turn it into a regression test. Neither quiet alerts nor a clean red team report proves that a system is secure.**

- Logs keep the evidence behind decisions and actions. Raw content is not recorded by default. It is encrypted and stored for a limited time only when enhanced audit mode is triggered.
- Alert baselines are set by use case and time period. Noise reduction cuts notifications but discards no records, and a person must review a rule before it is downgraded.
- Incident response preserves evidence during containment, enforces switches where tools execute, and cleans poisoned memory and knowledge bases separately.
- Red teams judge agents by their tool-call trajectories. A release gate defines its measurement contract before choosing thresholds and does not pass while any result is incomplete.
- During degradation, a single safety refusal affects only the current request, an unavailable safety checker degrades the whole system, and every model output passes the same safety check.

### Review and Exercises

1. Use a synthetic incident to rehearse the sequence “detect anomalous outbound activity → suspend permissions → preserve evidence → roll back → replay to verify.” Assign an owner to each step and specify what evidence will demonstrate completion.
2. Simulate a security policy denying a single request and a prolonged model service outage. Check whether the two scenarios trigger fallbacks of different scopes.
3. For one security gate, specify which samples count toward the denominator, the attack budget, the success criteria, and the threshold that blocks release.
