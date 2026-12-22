## Chapter Summary

**An architectural defense passes one test: mechanisms outside the model still enforce its constraints when an attacker controls every model output.**

- In a single session, keep at most two of untrusted content, sensitive access, and external actions. If all three are necessary, require deterministic checks or human confirmation. Review by a second model does not qualify. A gateway for irreversible actions catches the agent’s own mistakes.
- Dual LLMs, CaMeL, information flow control, and policy-based access control constrain control flow, data flow, or tool arguments. Each has its own coverage and costs. Policy decides before the call, based on provenance recorded by code.
- A sandbox must restrict both the file system and the network, with credentials kept outside it. Check each execution path that runs outside the sandbox.
- A delegation token records both the user and the agent that is acting. The authorization server narrows permissions at each step. A valid identity does not show that the user intends this action now.
- When selecting tools, first decide where checks must run. Then determine whether a tool provides deterministic constraints or probabilistic detection, and read the limits stated in its documentation.
- Frameworks provide integration points. Applications supply the decision logic. Approval binds to the actual arguments and their provenance, and the executor rechecks it and uses it only once.

### Review Questions and Exercises

1. Assume the model can propose any tool name and arguments. Check each call to determine whether it can bypass the policy integration points and whether the executor independently rechecks it.
2. Inspect the actual identity, audience, and scopes the resource server sees. Explain whether multiple levels of delegation can expand permissions.
3. Change one recipient argument after confirmation and verify that the original approval becomes invalid. Then check whether an approved request can be replayed.
