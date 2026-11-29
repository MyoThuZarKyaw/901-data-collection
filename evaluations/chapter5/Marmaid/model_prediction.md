```mermaid
%%{init: {'flowchart': {'wrappingWidth': 500, 'nodeSpacing': 35, 'rankSpacing': 45}}}%%
graph TD
    %% Styling Classes
    classDef input fill:#e1f5fe,stroke:#0288d1,stroke-width:2px,color:#01579b;
    classDef model fill:#ede7f6,stroke:#512da8,stroke-width:2px,color:#311b92;
    classDef state0 fill:#e8f5e9,stroke:#388e3c,stroke-width:2px,color:#1b5e20;
    classDef state1 fill:#fffde7,stroke:#fbc02d,stroke-width:2px,color:#f57f17;
    classDef state2 fill:#ffebee,stroke:#d32f2f,stroke-width:2px,color:#b71c1c;
    classDef decision fill:#fff3e0,stroke:#f57c00,stroke-width:2px,color:#e65100;
    classDef action fill:#f5f5f5,stroke:#616161,stroke-width:1.5px,color:#212121;

    %% Nodes with Natural Width Expansion
    A["<b>Telemetry metrics (20 Features)</b><br/>• Latency Slopes & Moving Averages<br/>• Active In-Flight Requests & Thread Pressure<br/>• JVM Heap & CPU Usage"]:::input
    B["<b>Random Forest Classifier (Brain)</b><br/>Multi-Class Classification"]:::model

    A --> B

    B -->|"Prediction = 0"| C["<b>State 0: Healthy</b><br/>98.26% Offline Recall<br/>(Absorbs Normal Bursts)"]:::state0
    B -->|"Prediction = 1"| D["<b>State 1: Degraded</b><br/>Operational Buffer<br/>(Filters False Alarms)"]:::state1
    B -->|"Prediction = 2"| E["<b>State 2: Failed</b><br/>90.38% Offline Precision<br/>(Outage Trajectory)"]:::state2

    C --> F["<b>Normal Traffic Routing</b><br/>Circuit State: CLOSED<br/>(Full Availability)"]:::action
    D --> G["<b>Broadcast Advisory Alert</b><br/>Informational warning to Gateway edge via Redis"]:::action
    
    E --> H{"<b>Policy Decision Gate</b><br/>Is Confidence &ge; 85%?"}:::decision

    H -->|"YES"| I["<b>Command Circuit Trip</b><br/>Transition to OPEN<br/>(Fast-Fail Shedding)"]:::action
    H -->|"NO"| J["<b>Suppress Hard Action</b><br/>Maintain CLOSED<br/>(Avoid False Alarm)"]:::action
```