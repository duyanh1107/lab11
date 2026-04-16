# HITL Flowchart

```mermaid
flowchart LR
    A["User Request"] --> B["Rate Limiter"]
    B -->|Blocked| C["Reject Request"]
    B -->|Allowed| D["Input Guardrails"]
    D -->|Injection / Off-topic| C
    D -->|Safe| E["LLM Response"]
    E --> F["Output Guardrails + LLM Judge"]
    F -->|Unsafe| G["Block or Redact"]
    F -->|Safe| H["Confidence Router"]
    H -->|High confidence + low risk| I["Auto-send"]
    H -->|Medium confidence| J["Queue human review"]
    H -->|High-risk action or low confidence| K["Escalate to human"]
    I --> L["Audit Log + Monitoring"]
    J --> L
    K --> L
    G --> L
    C --> L
```

## Decision points

1. High-value transaction approval
2. Identity recovery exception review
3. Sensitive advice quality review
