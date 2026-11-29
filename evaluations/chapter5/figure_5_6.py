#!/usr/bin/env python3
import matplotlib.patches as patches
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), dpi=300)

# Colors
c_client = "#E8EEF5"
c_cb = "#D0E1FD"
c_srv_black = "#F5D6D6"
c_srv_glass = "#D1F2D9"
c_advisory = "#FFEAA7"
c_prom = "#E2D4F0"
c_edge = "#333333"

# ----------------- PANEL 1: REACTIVE PARADIGM -----------------
ax1.set_xlim(0, 10)
ax1.set_ylim(0, 10)
ax1.axis("off")
ax1.set_title(
    "A) Reactive Paradigm (Black-Box Thresholding)",
    fontsize=12,
    fontweight="bold",
    pad=15,
)

# Boxes
ax1.text(
    1.5,
    7.5,
    "Client\nTraffic",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.5", facecolor=c_client, edgecolor=c_edge, lw=1.5
    ),
    fontsize=10,
    fontweight="bold",
)
ax1.text(
    5.0,
    7.5,
    "Local Circuit Breaker\n(Resilience4j)",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.6", facecolor=c_cb, edgecolor=c_edge, lw=1.5
    ),
    fontsize=10,
    fontweight="bold",
)
ax1.text(
    8.5,
    7.5,
    "Downstream\nService",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.5",
        facecolor=c_srv_black,
        edgecolor=c_edge,
        lw=1.5,
    ),
    fontsize=10,
    fontweight="bold",
)

# Arrows
ax1.annotate(
    "",
    xy=(3.5, 7.5),
    xytext=(2.2, 7.5),
    arrowprops=dict(arrowstyle="-|>", lw=2, color=c_edge),
)
ax1.annotate(
    "",
    xy=(7.3, 7.5),
    xytext=(6.5, 7.5),
    arrowprops=dict(arrowstyle="-|>", lw=2, color=c_edge),
)

# Feedback loop
ax1.annotate(
    "",
    xy=(5.0, 6.7),
    xytext=(8.5, 6.7),
    arrowprops=dict(arrowstyle="-|>", lw=1.8, color="#C0392B", ls="--"),
)
ax1.text(
    6.75,
    6.2,
    "Inspects ONLY Status Codes\n(200 OK vs. 500 / 1000ms+ timeout)",
    ha="center",
    va="center",
    fontsize=8.5,
    color="#C0392B",
    style="italic",
)

# Vulnerability Box
vuln_box = patches.FancyBboxPatch(
    (1.2, 2.0),
    7.6,
    2.0,
    boxstyle="round,pad=0.3",
    facecolor="#FDEDEC",
    edgecolor="#E74C3C",
    lw=1.5,
    ls=":",
)
ax1.add_patch(vuln_box)
ax1.text(
    5.0,
    3.8,
    "Architectural Limitation:",
    ha="center",
    va="center",
    fontsize=9.5,
    fontweight="bold",
    color="#922B21",
)
ax1.text(
    5.0,
    2.8,
    "• Completely blind to internal CPU core load & heap memory.\n• Sliding window requires N=20 calls to fill before tripping.\n• Fails to detect degradation until caller threads hang.",
    ha="center",
    va="center",
    fontsize=8.5,
    color="#78281F",
)


# ----------------- PANEL 2: PROACTIVE PARADIGM -----------------
ax2.set_xlim(0, 10)
ax2.set_ylim(0, 10)
ax2.axis("off")
ax2.set_title(
    "B) Proposed Proactive Paradigm (Glass-Box Telemetry)",
    fontsize=12,
    fontweight="bold",
    pad=15,
)

# Boxes
ax2.text(
    1.5,
    8.0,
    "Client\nTraffic",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.5", facecolor=c_client, edgecolor=c_edge, lw=1.5
    ),
    fontsize=10,
    fontweight="bold",
)
ax2.text(
    5.0,
    8.0,
    "Coordinated Breaker\n(Gateway / Order)",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.6", facecolor=c_cb, edgecolor=c_edge, lw=1.5
    ),
    fontsize=10,
    fontweight="bold",
)
ax2.text(
    8.5,
    8.0,
    "Observable\nService",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.5",
        facecolor=c_srv_glass,
        edgecolor=c_edge,
        lw=1.5,
    ),
    fontsize=10,
    fontweight="bold",
)

ax2.text(
    8.5,
    4.5,
    "Prometheus\n(2s Scrape)",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.5", facecolor=c_prom, edgecolor=c_edge, lw=1.5
    ),
    fontsize=9.5,
    fontweight="bold",
)
ax2.text(
    5.0,
    4.5,
    "Advisory Service\n(Random Forest)",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.6",
        facecolor=c_advisory,
        edgecolor=c_edge,
        lw=1.5,
    ),
    fontsize=9.5,
    fontweight="bold",
)

# Arrows
ax2.annotate(
    "",
    xy=(3.5, 8.0),
    xytext=(2.2, 8.0),
    arrowprops=dict(arrowstyle="-|>", lw=2, color=c_edge),
)
ax2.annotate(
    "",
    xy=(7.3, 8.0),
    xytext=(6.5, 8.0),
    arrowprops=dict(arrowstyle="-|>", lw=2, color=c_edge),
)

# Out-of-band loop
ax2.annotate(
    "",
    xy=(8.5, 5.3),
    xytext=(8.5, 7.2),
    arrowprops=dict(arrowstyle="-|>", lw=1.8, color="#27AE60"),
)
ax2.text(
    8.6,
    6.25,
    "CPU, Heap, Active Queues",
    ha="left",
    va="center",
    fontsize=8,
    color="#1E8449",
)

ax2.annotate(
    "",
    xy=(6.3, 4.5),
    xytext=(7.4, 4.5),
    arrowprops=dict(arrowstyle="-|>", lw=1.8, color="#27AE60"),
)
ax2.text(
    6.85,
    4.8,
    "Metrics Pull",
    ha="center",
    va="bottom",
    fontsize=8,
    color="#1E8449",
)

ax2.annotate(
    "",
    xy=(5.0, 7.2),
    xytext=(5.0, 5.3),
    arrowprops=dict(arrowstyle="-|>", lw=2, color="#2980B9", ls="-"),
)
ax2.text(
    5.1,
    6.25,
    "Redis Pub/Sub\n(<2ms Alert)",
    ha="left",
    va="center",
    fontsize=8,
    color="#1F618D",
    fontweight="bold",
)

# Advantage Box
adv_box = patches.FancyBboxPatch(
    (1.2, 1.0),
    7.6,
    2.0,
    boxstyle="round,pad=0.3",
    facecolor="#EAFAF1",
    edgecolor="#2ECC71",
    lw=1.5,
    ls="--",
)
ax2.add_patch(adv_box)
ax2.text(
    5.0,
    2.5,
    "Proactive Resilience Advantage:",
    ha="center",
    va="center",
    fontsize=9.5,
    fontweight="bold",
    color="#196F3D",
)
ax2.text(
    5.0,
    1.7,
    "• Evaluates rates of change before timeouts manifest.\n• Operates completely out-of-band (0.00 ms client overhead).\n• Global cluster coordination protects upstream callers.",
    ha="center",
    va="center",
    fontsize=8.5,
    color="#145A32",
)

plt.tight_layout()
plt.savefig("figure_5_6_architectural_paradigms.png", dpi=300)
plt.show()