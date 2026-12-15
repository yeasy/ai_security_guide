## Chapter Summary

Test the boundaries the architecture enforces. Who can read each dataset or perform each action? Which restrictions survive a detection failure? Several checks that rely on the same model’s judgment may share the same weaknesses.

Content generation and autonomous tool use require controls at different stages. Apply the same rigor to permissions, development practices, privacy, and the supply chain.

### Review and Exercises

1. Draw a data flow diagram for an application that can search documents and send email. Label each connection that crosses a boundary with the credentials used, the basis for authorization, and the point where access can be denied.
2. Assume that each detection layer fails in turn. Describe the remaining restrictions on access, execution, and outbound traffic. List the actions that still require human confirmation.
3. Review a model or dependency update. Document source verification, regression tests, and the materials needed for rollback.
