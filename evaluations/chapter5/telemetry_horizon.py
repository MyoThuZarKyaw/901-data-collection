#!/usr/bin/env python3
import matplotlib.patches as patches
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 4.2), dpi=300)
ax = plt.gca()

# Timeline baseline
ax.plot([0, 5.2], [0, 0], color="#2C3E50", lw=2.5, zorder=2)
ax.annotate(
    "",
    xy=(5.3, 0),
    xytext=(5.1, 0),
    arrowprops=dict(arrowstyle="->", lw=2.5, color="#2C3E50"),
)
ax.text(
    5.35,
    -0.03,
    "Time (s)",
    fontsize=11,
    fontweight="bold",
    va="center",
    color="#2C3E50",
)

# Tick marks
for t in [0, 1, 2, 3, 4, 5]:
    ax.plot([t, t], [-0.08, 0.08], color="#2C3E50", lw=1.8)
    ax.text(t, -0.22, f"{t}.0s", ha="center", fontsize=10, color="#34495E")

# Blind zone highlight box
rect = patches.FancyBboxPatch(
    (0.1, 0.25),
    1.75,
    0.7,
    boxstyle="round,pad=0.04",
    facecolor="#FDEDEC",
    edgecolor="#E74C3C",
    linestyle="--",
    lw=1.5,
    zorder=3,
)
ax.add_patch(rect)
ax.text(
    0.98,
    0.6,
    "TELEMETRY BLIND ZONE (1.7s Delay)\nFault Active in Container Runtime\n(Prometheus has NOT scraped yet)",
    ha="center",
    va="center",
    fontsize=9.5,
    color="#C0392B",
    fontweight="bold",
)

# Key Event 1: Fault Injected
ax.plot([0.3, 0.3], [0, 1.25], color="#E74C3C", lw=2, linestyle=":")
ax.scatter([0.3], [0], color="#E74C3C", s=90, zorder=4)
ax.annotate(
    "Fault Occurs\nat T = 0.3s\n(e.g., Crash / Spike)",
    xy=(0.3, 1.25),
    xytext=(0.3, 1.55),
    ha="center",
    fontsize=9.5,
    fontweight="bold",
    color="#C0392B",
    arrowprops=dict(arrowstyle="->", color="#C0392B", lw=1.5),
)

# Key Event 2: Prometheus Scrape 1
ax.plot([2.0, 2.0], [0, 1.25], color="#2980B9", lw=2, linestyle="-")
ax.scatter([2.0], [0], color="#2980B9", s=90, zorder=4)
ax.annotate(
    "Prometheus Scrape\nat T = 2.0s\n(Metrics Ingested)",
    xy=(2.0, 1.25),
    xytext=(2.0, 1.55),
    ha="center",
    fontsize=9.5,
    fontweight="bold",
    color="#2980B9",
    arrowprops=dict(arrowstyle="->", color="#2980B9", lw=1.5),
)

# Key Event 3: Model Inference & Actuation
ax.plot([2.45, 2.45], [0, -0.65], color="#27AE60", lw=2, linestyle="--")
ax.scatter([2.45], [0], color="#27AE60", s=90, zorder=4)
ax.annotate(
    "Model Inference (~420ms)\n& Redis Broadcast\n(CB Trips to OPEN)",
    xy=(2.45, -0.65),
    xytext=(2.45, -1.35),
    ha="center",
    fontsize=9.5,
    fontweight="bold",
    color="#27AE60",
    arrowprops=dict(arrowstyle="->", color="#27AE60", lw=1.5),
)

# Key Event 4: Prometheus Scrape 2
ax.plot([4.0, 4.0], [0, 1.25], color="#2980B9", lw=2, linestyle="-")
ax.scatter([4.0], [0], color="#2980B9", s=90, zorder=4)
ax.annotate(
    "Next Scrape\nat T = 4.0s\n(Telemetry Refreshes)",
    xy=(4.0, 1.25),
    xytext=(4.0, 1.55),
    ha="center",
    fontsize=9.5,
    fontweight="bold",
    color="#2980B9",
    arrowprops=dict(arrowstyle="->", color="#2980B9", lw=1.5),
)

# Formatting
ax.set_xlim(-0.3, 5.8)
ax.set_ylim(-1.4, 2.1)
ax.axis("off")
plt.title(
    "The Telemetry Horizon — Detection Delay Imposed by Discrete Scrape Intervals",
    fontsize=11.5,
    fontweight="bold",
    pad=15,
    color="#2C3E50",
)

plt.tight_layout()
plt.savefig("telemetry_horizon.png", dpi=300)
#plt.show()