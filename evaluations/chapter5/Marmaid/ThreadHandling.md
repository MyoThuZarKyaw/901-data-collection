```marmaid
flowchart TB
 subgraph PathA["1. Cascading Failure Progression (Reactive Baseline)"]
    direction TB
        GW1["API Gateway"]
        C1["Client Traffic JMeter"]
        OS1["order-service"]
        IS1["inventory-service <br><b>STALLED</b>"]
        TE["Thread Exhaustion"]
        CC["Gateway Queues Stall <br><b>CASCADING COLLAPSE</b>"]
  end
 subgraph PathB["2. Proactive Edge Shedding (Proposed Architecture)"]
    direction TB
        GW2["API Gateway <br><b>Circuit Breaker OPEN</b>"]
        C2["Client Traffic JMeter"]
        OS2["order-service <br><b>Threads Protected</b>"]
        IS2["inventory-service <br><b>Isolated Target</b>"]
        ADV["ML Advisory"]
  end
    C1 --> GW1
    GW1 --> OS1
    OS1 -- Slow Socket Calls 1000ms+ --> IS1
    OS1 -. Thread Pool Fills to 132 .-> TE
    TE -. Queue Backlog Expands .-> CC
    C2 --> GW2
    GW2 -- "Fast-Fail in &lt;5ms <br>HTTP 503 Shedding" --> C2
    GW2 -. Blocked at Edge .-x OS2
    OS2 -. No Network Calls .-x IS2
    ADV -. Early Alert via Redis .-> GW2

    style IS1 fill:#ffcccc,stroke:#cc0000,stroke-width:2px
    style TE fill:#ffdddd,stroke:#cc0000,stroke-dasharray: 5 5
    style CC fill:#ff9999,stroke:#990000,stroke-width:2px
    style GW2 fill:#cce5ff,stroke:#004085,stroke-width:2px
    style OS2 fill:#d4edda,stroke:#155724,stroke-width:2px
    style ADV fill:#fff3cd,stroke:#856404,stroke-width:1.5px
```