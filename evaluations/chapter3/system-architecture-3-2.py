#!/usr/bin/env python3
import matplotlib.patches as patches
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(13, 8), dpi=300)
ax.set_xlim(0, 13)
ax.set_ylim(0, 8.5)
ax.axis("off")

# Styling colors
c_gateway = "#1f4e79"
c_service = "#2e75b6"
c_telemetry = "#70ad47"
c_advisor = "#c00000"
c_bus = "#ed7d31"
bg_container = "#f2f2f2"

# Podman Network Boundary
net_box = patches.FancyBboxPatch(
    (0.4, 0.4),
    12.2,
    7.7,
    boxstyle="round,pad=0.2,rounding_size=0.2",
    edgecolor="#a6a6a6",
    facecolor=bg_container,
    alpha=0.35,
    linewidth=1.5,
    linestyle="--",
)
ax.add_patch(net_box)
ax.text(
    0.7,
    7.8,
    "Containerized Environment (Podman Bridge Network)",
    fontsize=10,
    fontstyle="italic",
    fontweight="bold",
    color="#595959",
)

# 1. Client
ax.text(
    1.1,
    6.3,
    "Client / JMeter\nLoad Generator",
    ha="center",
    va="center",
    fontsize=9.5,
    fontweight="bold",
    bbox=dict(
        boxstyle="round,pad=0.4",
        edgecolor="#595959",
        facecolor="#ffffff",
        lw=1.5,
    ),
)

# 2. Gateway
gw_box = patches.FancyBboxPatch(
    (2.6, 5.4),
    2.5,
    1.8,
    boxstyle="round,pad=0.2,rounding_size=0.15",
    edgecolor=c_gateway,
    facecolor="#ffffff",
    lw=2,
)
ax.add_patch(gw_box)
ax.text(
    3.85,
    6.7,
    "Spring Cloud Gateway",
    ha="center",
    va="center",
    fontsize=10,
    fontweight="bold",
    color=c_gateway,
)
ax.text(
    3.85,
    6.1,
    "• Ingress Routing\n• Resilience4j CB\n• Redis Alert Listener",
    ha="center",
    va="center",
    fontsize=8.5,
    color="#262626",
)

# 3. Order Service
order_box = patches.FancyBboxPatch(
    (5.9, 5.4),
    2.5,
    1.8,
    boxstyle="round,pad=0.2,rounding_size=0.15",
    edgecolor=c_service,
    facecolor="#ffffff",
    lw=2,
)
ax.add_patch(order_box)
ax.text(
    7.15,
    6.7,
    "order-service",
    ha="center",
    va="center",
    fontsize=10,
    fontweight="bold",
    color=c_service,
)
ax.text(
    7.15,
    6.1,
    "• Business Orchestrator\n• Outgoing Resilience4j\n• Redis Alert Listener",
    ha="center",
    va="center",
    fontsize=8.5,
    color="#262626",
)

# 4. Downstream Services
inv_box = patches.FancyBboxPatch(
    (9.4, 6.2),
    2.7,
    1.3,
    boxstyle="round,pad=0.2,rounding_size=0.15",
    edgecolor=c_service,
    facecolor="#ffffff",
    lw=1.8,
)
ax.add_patch(inv_box)
ax.text(
    10.75,
    6.95,
    "inventory-service",
    ha="center",
    va="center",
    fontsize=9.5,
    fontweight="bold",
    color=c_service,
)
ax.text(
    10.75,
    6.55,
    "[Target Target / Chaos Monkey]",
    ha="center",
    va="center",
    fontsize=8,
    color=c_advisor,
)

pay_box = patches.FancyBboxPatch(
    (9.4, 4.6),
    2.7,
    1.3,
    boxstyle="round,pad=0.2,rounding_size=0.15",
    edgecolor=c_service,
    facecolor="#ffffff",
    lw=1.8,
)
ax.add_patch(pay_box)
ax.text(
    10.75,
    5.4,
    "payment-service",
    ha="center",
    va="center",
    fontsize=9.5,
    fontweight="bold",
    color=c_service,
)
ax.text(
    10.75,
    4.95,
    "[Synchronous Downstream]",
    ha="center",
    va="center",
    fontsize=8,
    color="#595959",
)

# Synchronous Call Arrows
ax.annotate(
    "",
    xy=(2.6, 6.3),
    xytext=(2.0, 6.3),
    arrowprops=dict(arrowstyle="-|>", color="#262626", lw=1.8),
)
ax.annotate(
    "",
    xy=(5.9, 6.3),
    xytext=(5.1, 6.3),
    arrowprops=dict(arrowstyle="-|>", color="#262626", lw=1.8),
)
ax.annotate(
    "",
    xy=(9.4, 6.8),
    xytext=(8.4, 6.5),
    arrowprops=dict(arrowstyle="-|>", color="#262626", lw=1.8),
)
ax.annotate(
    "",
    xy=(9.4, 5.3),
    xytext=(8.4, 6.1),
    arrowprops=dict(arrowstyle="-|>", color="#262626", lw=1.8),
)

# 5. Observability Tier (Middle Layer)
prom_box = patches.FancyBboxPatch(
    (6.8, 2.7),
    2.5,
    1.4,
    boxstyle="round,pad=0.2,rounding_size=0.15",
    edgecolor=c_telemetry,
    facecolor="#ffffff",
    lw=2,
)
ax.add_patch(prom_box)
ax.text(
    8.05,
    3.65,
    "Prometheus Server",
    ha="center",
    va="center",
    fontsize=9.5,
    fontweight="bold",
    color=c_telemetry,
)
ax.text(
    8.05,
    3.15,
    "• 2s Metric Scrapes\n• JVM Heap / CPU / Latency",
    ha="center",
    va="center",
    fontsize=8.5,
    color="#262626",
)

jaeger_box = patches.FancyBboxPatch(
    (10.0, 2.7),
    2.1,
    1.4,
    boxstyle="round,pad=0.2,rounding_size=0.15",
    edgecolor="#7f7f7f",
    facecolor="#ffffff",
    lw=1.5,
)
ax.add_patch(jaeger_box)
ax.text(
    11.05,
    3.65,
    "Jaeger Tracing",
    ha="center",
    va="center",
    fontsize=9.5,
    fontweight="bold",
    color="#595959",
)
ax.text(
    11.05,
    3.15,
    "• W3C Context Spans\n• Baseline Inspection",
    ha="center",
    va="center",
    fontsize=8,
    color="#595959",
)

# Telemetry Collection Arrows (Downwards)
ax.annotate(
    "OTel Agents",
    xy=(8.05, 4.1),
    xytext=(8.05, 5.4),
    ha="center",
    fontsize=8,
    color=c_telemetry,
    fontweight="bold",
    arrowprops=dict(
        arrowstyle="-|>", color=c_telemetry, lw=1.5, linestyle=":"
    ),
)

# 6. ML Advisory Daemon & Redis (Bottom Layer)
adv_box = patches.FancyBboxPatch(
    (2.6, 0.9),
    2.8,
    1.8,
    boxstyle="round,pad=0.2,rounding_size=0.15",
    edgecolor=c_advisor,
    facecolor="#ffffff",
    lw=2,
)
ax.add_patch(adv_box)
ax.text(
    4.0,
    2.25,
    "Python Advisory Daemon",
    ha="center",
    va="center",
    fontsize=9.5,
    fontweight="bold",
    color=c_advisor,
)
ax.text(
    4.0,
    1.6,
    "• 1s Periodic Polling\n• 20 Engineered Features\n• Random Forest Classifier\n• 85% Confidence Policy",
    ha="center",
    va="center",
    fontsize=8,
    color="#262626",
)

redis_box = patches.FancyBboxPatch(
    (6.2, 0.9),
    2.1,
    1.4,
    boxstyle="round,pad=0.2,rounding_size=0.15",
    edgecolor=c_bus,
    facecolor="#ffffff",
    lw=2,
)
ax.add_patch(redis_box)
ax.text(
    7.25,
    1.85,
    "Redis Pub/Sub",
    ha="center",
    va="center",
    fontsize=9.5,
    fontweight="bold",
    color=c_bus,
)
ax.text(
    7.25,
    1.35,
    "• Async Message Bus\n• <2ms Transit",
    ha="center",
    va="center",
    fontsize=8,
    color="#262626",
)

# Out-of-band feedback loop arrows
ax.annotate(
    "HTTP Range Query (20 metrics)",
    xy=(4.5, 2.7),
    xytext=(6.8, 3.2),
    ha="center",
    fontsize=8,
    color="#595959",
    arrowprops=dict(arrowstyle="-|>", color="#595959", lw=1.5, linestyle="--"),
)

ax.annotate(
    "Broadcast Alert",
    xy=(6.2, 1.6),
    xytext=(5.4, 1.6),
    arrowprops=dict(arrowstyle="-|>", color=c_advisor, lw=1.8),
)

# Trip Command Arrow up to Gateway & Order
ax.annotate(
    "cb.transitionToOpenState()",
    xy=(3.85, 5.4),
    xytext=(6.2, 2.3),
    ha="center",
    fontsize=8,
    fontweight="bold",
    color=c_advisor,
    arrowprops=dict(
        arrowstyle="-|>",
        color=c_advisor,
        lw=2,
        connectionstyle="arc3,rad=-0.15",
    ),
)

plt.tight_layout()
plt.savefig("figure_3_2_system_architecture.png", dpi=300, bbox_inches="tight")
print("Saved: figure_3_2_system_architecture.png")