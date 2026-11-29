#!/usr/bin/env python3
import matplotlib.patches as patches
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(12, 6.5), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 10)
ax.axis("off")

ax.set_title(
    "Figure 5.7: Proactive Circuit Breaking as a Shock Absorber During Auto-Scaling Lag",
    fontsize=12,
    fontweight="bold",
    pad=20,
)

# Timeline background shading for Autoscaler Lag Window
lag_rect = patches.Rectangle(
    (25, 0.8),
    50,
    8.4,
    facecolor="#F4F6F6",
    edgecolor="#BDC3C7",
    lw=1.5,
    ls="--",
)
ax.add_patch(lag_rect)
ax.text(
    50,
    9.4,
    "AUTOSCALER PROVISIONING LAG WINDOW (~30 to 60 Seconds)",
    ha="center",
    va="center",
    fontsize=10,
    fontweight="bold",
    color="#5D6D7E",
)
ax.text(
    50,
    9.0,
    "(Metrics Evaluation + Node Scheduling + Spring Boot JVM Initialization + Warm-Up)",
    ha="center",
    va="center",
    fontsize=8,
    style="italic",
    color="#7F8C8D",
)

# Timeline Axis
ax.annotate(
    "",
    xy=(95, 1.2),
    xytext=(5, 1.2),
    arrowprops=dict(arrowstyle="-|>", lw=2, color="#333333"),
)
ax.text(95, 0.8, "Time (s)", ha="right", va="center", fontsize=9, style="italic")

# Time Markers
time_points = [
    (10, "T = 0s\nLoad Surge"),
    (25, "T = 15s\nDegradation"),
    (75, "T = 60s\nNew Pods Ready"),
    (90, "T = 75s\nNormal"),
]
for x, label in time_points:
    ax.plot([x, x], [1.1, 1.3], color="#333333", lw=1.5)
    ax.text(x, 0.5, label, ha="center", va="center", fontsize=8.5)

# --- TOP LANE: TRADITIONAL SYSTEM (WITHOUT PROACTIVE BREAKER) ---
ax.text(
    6,
    7.5,
    "WITHOUT PROACTIVE BREAKER\n(Reactive / Traditional)",
    ha="left",
    va="center",
    fontsize=9.5,
    fontweight="bold",
    color="#922B21",
)

# Step 1
ax.text(
    18,
    6.2,
    "Traffic Surge\narrives",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.3",
        facecolor="#FADBD8",
        edgecolor="#E74C3C",
        lw=1.2,
    ),
    fontsize=8,
)
# Step 2
ax.text(
    40,
    6.2,
    "Tomcat Worker Threads\nSaturate (132 threads)\nSockets Hang (>1000ms)",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.4",
        facecolor="#F5B7B1",
        edgecolor="#C0392B",
        lw=1.5,
    ),
    fontsize=8,
    fontweight="bold",
)
# Step 3
ax.text(
    63,
    6.2,
    "Pods Crash (OOM / Starvation)\nCascades to Upstream Gateway",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.4",
        facecolor="#E6B0AA",
        edgecolor="#922B21",
        lw=1.5,
    ),
    fontsize=8,
    fontweight="bold",
)
# Step 4
ax.text(
    86,
    6.2,
    "Total Cluster Outage\nAutoscaler fails into broken cluster",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.3",
        facecolor="#FADBD8",
        edgecolor="#E74C3C",
        lw=1.2,
    ),
    fontsize=8,
)

# Arrows Top Lane
ax.annotate(
    "",
    xy=(30, 6.2),
    xytext=(24, 6.2),
    arrowprops=dict(arrowstyle="-|>", lw=1.5, color="#C0392B"),
)
ax.annotate(
    "",
    xy=(53, 6.2),
    xytext=(50, 6.2),
    arrowprops=dict(arrowstyle="-|>", lw=1.5, color="#C0392B"),
)
ax.annotate(
    "",
    xy=(76, 6.2),
    xytext=(73, 6.2),
    arrowprops=dict(arrowstyle="-|>", lw=1.5, color="#C0392B"),
)

# --- BOTTOM LANE: WITH PROACTIVE CIRCUIT BREAKER ---
ax.text(
    6,
    3.5,
    "WITH PROACTIVE BREAKER\n(Proposed Architecture)",
    ha="left",
    va="center",
    fontsize=9.5,
    fontweight="bold",
    color="#196F3D",
)

# Step 1
ax.text(
    18,
    2.3,
    "Traffic Surge\narrives",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.3",
        facecolor="#D5F5E3",
        edgecolor="#2ECC71",
        lw=1.2,
    ),
    fontsize=8,
)
# Step 2
ax.text(
    40,
    2.3,
    "Advisory Detects Queue Slopes\nTrips Breaker in 6 - 12s\nFast-Fails Traffic (<5ms)",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.4",
        facecolor="#A9DFBF",
        edgecolor="#27AE60",
        lw=1.5,
    ),
    fontsize=8,
    fontweight="bold",
)
# Step 3
ax.text(
    65,
    2.3,
    "SHOCK ABSORBER EFFECT:\nExisting Pods Remain Alive in Idle State",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.4",
        facecolor="#A3E4D7",
        edgecolor="#16A085",
        lw=1.5,
    ),
    fontsize=8,
    fontweight="bold",
)
# Step 4
ax.text(
    86,
    2.3,
    "New Pods Online\nCircuit resets to CLOSED\nNormal Routing Resumes",
    ha="center",
    va="center",
    bbox=dict(
        boxstyle="round,pad=0.3",
        facecolor="#D5F5E3",
        edgecolor="#2ECC71",
        lw=1.2,
    ),
    fontsize=8,
)

# Arrows Bottom Lane
ax.annotate(
    "",
    xy=(28, 2.3),
    xytext=(24, 2.3),
    arrowprops=dict(arrowstyle="-|>", lw=1.5, color="#27AE60"),
)
ax.annotate(
    "",
    xy=(53, 2.3),
    xytext=(49, 2.3),
    arrowprops=dict(arrowstyle="-|>", lw=1.5, color="#27AE60"),
)
ax.annotate(
    "",
    xy=(80, 2.3),
    xytext=(76, 2.3),
    arrowprops=dict(arrowstyle="-|>", lw=1.5, color="#27AE60"),
)

plt.tight_layout()
plt.savefig("figure_5_7_autoscaler_shock_absorber.png", dpi=300)
#plt.show()