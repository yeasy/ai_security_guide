## Chapter Summary

An architectural defense must enforce its constraints even if an attacker controls every model output. Capability separation, isolation of control flow from data flow, sandboxing, egress checks, and delegated authorization each restrict different paths. Check what each mechanism covers and which paths can bypass it.

Before a call, policy checks the action and its arguments. During execution, the sandbox restricts file system and network access. Identity and delegation limit which resources are accessible. Credentials should stay outside the restricted execution environment, and delegation can only narrow permissions. Authentication alone does not establish that the model understood the user’s intent.

Frameworks provide hooks. Applications supply the decision logic. Confirmation should bind to the actual arguments and their provenance. The executor should revalidate the approval and use it only once. When selecting tools, first determine where checks must run. Then assess the mechanisms each tool supports, gaps in coverage, and operational requirements.

### Review Questions and Exercises

1. Assume the model can propose any tool name and arguments. Check each call to determine whether it can bypass the policy hooks and whether the executor independently rechecks it.
2. Inspect the actual identity, audience, and scopes the resource server sees. Explain whether multiple levels of delegation can expand permissions.
3. Change one recipient argument after confirmation and verify that the original approval becomes invalid. Then check whether an approved request can be replayed.
