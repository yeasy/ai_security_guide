## Chapter Summary

Prompt injection occurs when a model treats text in task materials as instructions. Model direct user input and external content as separate threats. External content can reach a model through retrieval, tool results, and messages passed between applications.

System prompts, source labels, and detectors can reduce attack success rates. On their own, they cannot limit the worst-case consequences. When evaluating defenses, assume that an attacker controls the model’s output. Then check whether permissions, execution environment restrictions, and egress controls still hold. Long contexts complicate coverage and increase costs. Low success rates for a handful of static payloads provide insufficient grounds for a security guarantee.

### Review and Exercises

1. For an email summarization assistant, identify who supplies the user request, the email body, and the tool results. Suppose the email body asks the assistant to send an attachment externally. Identify where the system should deny that action independently of the model.
2. Design a record for a defense evaluation. Specify the attacker’s knowledge, the attempt budget, whether the evaluation uses static or adaptive attacks, and the false rejection rate for legitimate requests.
