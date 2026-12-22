## Chapter Summary

**Prompt injection cannot yet be eliminated inside the model, so conclusions about system security must rest on controls that still hold after the model has been deceived.**

- **Paths**. Direct injection arrives in user input. Indirect injection arrives in web pages, emails, search results, and other external material, and it can spread further through multistage processing, shared storage, and messages between applications. Model the two paths separately.
- **Cases**. The consequences depend on the permissions the model held at the time, such as publishing automatically, reading files and credentials, or writing to a shared cache.
- **Defenses**. System prompt hardening, source marking, detectors, and instruction hierarchy training only lower the success rate. Session isolation, tool parameter validation, least privilege, sandboxes, and human confirmation bound to specific parameters limit the worst case.
- **Evaluation**. When citing an attack success rate, state whether the attacker knew the defense, how many attempts were allowed, and whether the attacks were static or adaptive. Report utility as well.
- **Long contexts**. When scanning long text, overlap adjacent segments and record any range left unscanned. Attacks can be missed even when everything has been inspected.

### Review and Exercises

1. For an email summarization assistant, identify who supplies the user request, the email body, and the tool results. Suppose the email body asks the assistant to send an attachment externally. Identify where the system should deny that action independently of the model.
2. Design a record for a defense evaluation. Specify the attacker’s knowledge, the attempt budget, whether the evaluation uses static or adaptive attacks, and the false rejection rate for legitimate requests.
