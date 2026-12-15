## Chapter Summary

The email and document assistant illustrates the full design process. Identify attack chains in a basic implementation, separate capabilities and data flows, and repeat the same attacks to verify the defenses. The security overview organizes these steps by runtime sequence and component responsibilities, making it easier to check authorization, parameters, credentials, outbound destinations, and stopping conditions at each stage.

Applying this method to a specific scenario requires a fresh review of the resources and actions involved. For coding agents, the scope must include configuration, generated code, and continuous integration. A component the agent cannot modify should determine whether tests passed. Other business scenarios need their own deployment and acceptance plans. Payment systems also require a check that actual execution matches the authorization.

Covert sabotage and misalignment evaluations further test the boundaries when the model itself becomes a threat. Oversight must account for behavior across steps. Execution permissions, human confirmation, and environment isolation limit the actual consequences. Changes to models, tools, skills, or permission settings require teams to revalidate the relevant assumptions and test cases.

### Review and Exercises

1. Choose an attack chain from the email and document assistant. List the components it traverses, the points where it can be blocked, and the residual risks. Use the checklist in [14.2](14.2_security_panorama.md) to identify any missing controls.
2. Choose a coding agent or one of the business scenarios in [14.4](14.4_scenario_playbooks.md). Specify the required controls, execution path, and acceptance test cases. If the scenario involves payments, also check whether authorization binds the actual transaction parameters and whether execution can continue after the budget changes.
3. Choose a synthetic scenario in which the agent completes the primary task but secretly takes an extra action. Explain what a single output review would miss and which execution records could reveal the extra action. Compare the scenario with the misalignment stress tests in [14.7](14.7_agentic_misalignment.md) and identify the assumptions each evaluation tests.
4. List the most recent changes to models, tools, or skills. Indicate which existing tests have been rerun and which security assumptions remain unverified.
