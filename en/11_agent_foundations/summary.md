## Chapter Summary

**The model only makes requests. Any action that could cause harm must first pass a check outside the model.** Whether an error originates in the model or in manipulation by external content, the consequences are the same, and so is the check.

- When untrusted content, sensitive access, and external actions coexist, separate these capabilities or require deterministic validation or human confirmation for specific actions.
- Permission governance must examine combinations of tools, narrow authorization for each task, and use reversibility to decide when a person must confirm.
- Audit records must capture sources, call arguments, policy decisions, approvals, and execution results. Without them, no one can determine which input caused an action.
- For financial transactions, keep private keys and signing decisions independent of the model. Check the amount, recipient, and cumulative limits before signing, and send high-value transactions through multiple human signatures and a timelock. For authorization credentials and trusted budgets, see [14.5](../14_agent_practice/14.5_payment_security.md).

The CAS principle in [11.5](11.5_cas_principle.md) uses the following definitions:

- **Generality**: The scope of tasks is not limited in advance.
- **Autonomy**: Only rules established before the system reads untrusted content can authorize consequential decisions. Any subsequent human confirmation means the system is no longer autonomous.
- **Security**: The consequences of untrusted content stay within the bounds approved by a trusted authority. That authority is either a set of rules or a person who confirms actions at runtime. Mechanisms outside the model enforce those bounds.

Under these definitions, no system can achieve all three properties. Security and autonomy require rules to authorize all actions, which limits the scope of tasks. Security and generality require human confirmation for some consequences that rules cannot fully specify. Generality and autonomy leave only probabilistic safeguards.

### Review and Exercises

1. Trace an external email through the system. List the parameters it can influence and identify who validates each one before execution.
2. Consider two designs. One rejects requests outside the scope of the rules outright. The other asks a person to confirm them. Use the definitions in [11.5](11.5_cas_principle.md) to explain the CAS trade-offs for each design.
3. Draw the signing boundary for an agent that can read web pages and propose funds transfers. Indicate who holds the private key, which limits must be checked before signing, and who approves new recipient addresses.
