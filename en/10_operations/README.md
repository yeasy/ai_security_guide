# Chapter 10 Security Operations and Monitoring

Security operations teams investigate anomalies, determine when to declare an incident, and verify fixes. Logs must support those decisions, and alerts need clear escalation criteria. Define how the service can operate at reduced capacity during a disruption and how regression tests will detect recurrence.

## Learning Objectives

After reading this chapter, you should be able to:

1. Design security alert log fields and use tiered redaction to balance privacy protection with root cause analysis.
2. Distinguish rule-based, statistical, and machine learning (ML) approaches to anomaly detection, assign alerts priorities from P0 to P3, and explain how noise reduction and baseline calibration control false positives.
3. Respond to runtime security incidents using a playbook that covers detection and analysis, containment, eradication, recovery, review, and communication. Turn incident payloads into red-team regression cases.
4. Explain why a red team’s finding of “no vulnerabilities” cannot prove a system is secure, and define a measurement contract and thresholds for attack success rate (ASR) at CI/CD security gates.
5. Design L1–L4 levels of service degradation and a last-resort fallback. Explain why a single safety refusal should not change the system-wide degradation level.

## Reading Path

Follow the evidence trail for an incident from logging and monitoring ([10.1](10.1_monitoring.md)) through alert assessment ([10.2](10.2_anomaly_detection.md)) to incident response ([10.3](10.3_incident_response.md)). Sections [10.4](10.4_red_teaming.md) and [10.6](10.6_modern_redteam_tools.md) show how to turn incidents into ongoing evaluations. Section [10.5](10.5_fallback_strategy.md) covers how to define conditions for degrading and restoring service during disruptions.
