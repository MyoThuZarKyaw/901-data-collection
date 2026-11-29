%%{init: {'flowchart': {'wrappingWidth': 500, 'nodeSpacing': 35, 'rankSpacing': 45}}}%%
flowchart TD
    A["Incoming Redis Alert<br/>FAILED, Confidence ≥ 0.85"] --> B{"Is Current State<br/>CLOSED?"}
    B -->|No| C["Skip Alert<br/>Ignore if OPEN or HALF_OPEN"]
    B -->|Yes| D{"Last Change<br/>≤ 10 seconds?"}
    D -->|Yes| E["Ignore Alert<br/>Cooldown Active: Prevent Flapping"]
    D -->|No| F["cb.transitionToOpenState()"]

    style A fill:#E3F2FD;
    style C fill:#fce4e4,stroke:#c62828,color:#333
    style E fill:#fff3cd,stroke:#d69e00,color:#333
    style F fill:#d4edda,stroke:#2e7d32,color:#333