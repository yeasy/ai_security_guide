## Chapter Summary

**Judge an architecture by the boundaries it actually enforces: who can read which data, who can perform which actions, and what still limits an attacker after a detector fails.**

- Stacking detectors only lowers the miss rate, and detectors that share a model can fail together. Where actions are involved, at least one limit must not depend on a model’s judgment.
- Applications that mainly generate content can rely on checks at the input and output. Agents that run tools also need isolation, least privilege, and separation of control flow from data flow.
- Check permissions outside the model by user, tool, and data. Tier actions by reversibility and scope of impact, and send high-impact irreversible operations to a human for confirmation.
- Security requirements must be testable, and every improvement needs a regression case.
- Differential privacy, federated learning, confidential computing, and encrypted computation protect different stages, so combine them according to data flow. Remote attestation shows which code is running. It does not show that the code is trustworthy.
- A signature shows which identity an artifact came from, provenance shows how it was built, and an SBOM shows what it contains. All three work only if the consumer verifies them, and none proves that a component behaves safely.

### Review and Exercises

1. Draw a data flow diagram for an application that can search documents and send email. Label each connection that crosses a boundary with the credentials used, the basis for authorization, and the point where access can be denied.
2. Assume that each detection layer fails in turn. Describe the remaining restrictions on access, execution, and outbound traffic. List the actions that still require human confirmation.
3. Review a model or dependency update. Document source verification, regression tests, and the materials needed for rollback.
