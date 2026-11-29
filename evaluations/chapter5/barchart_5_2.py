#!/usr/bin/env python3
import matplotlib.pyplot as plt
import numpy as np

# Data from your empirical results
scenarios = [
    "Scenario 1\n(Latency Creep)",
    "Scenario 2\n(Concurrency Saturation)",
    "Scenario 6\n(Zero Lead-Time Fault)",
]
reactive_mttd = [20.0, 8.0, 6.0]
proactive_mttd = [12.0, 6.0, 7.0]

x = np.arange(len(scenarios))
width = 0.35

fig, ax = plt.subplots(figsize=(8, 5), dpi=300)

rects1 = ax.bar(
    x - width / 2,
    reactive_mttd,
    width,
    label="Reactive Baseline (Resilience4j)",
    color="#d9534f",
)
rects2 = ax.bar(
    x + width / 2,
    proactive_mttd,
    width,
    label="Proactive Framework (Proposed)",
    color="#2b7bba",
)

ax.set_ylabel("Mean Time to Detect (Seconds)", fontsize=11, fontweight="bold")
ax.set_title(
    "Detection Speed (MTTD) Comparison across Failure Scenarios",
    fontsize=12,
    fontweight="bold",
    pad=15,
)
ax.set_xticks(x)
ax.set_xticklabels(scenarios, fontsize=10)
ax.legend(frameon=True, fontsize=10)
ax.set_ylim(0, 25)
ax.grid(axis="y", linestyle="--", alpha=0.5)


# Add numbers on top of bars
def autolabel(rects, deltas=None):
    for i, rect in enumerate(rects):
        height = rect.get_height()
        text = f"{height:.1f}s"
        if deltas and deltas[i]:
            text += f"\n({deltas[i]})"
        ax.annotate(
            text,
            xy=(rect.get_x() + rect.get_width() / 2, height),
            xytext=(0, 3),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
        )


autolabel(rects1)
autolabel(rects2, ["-40%", "-25%", "Parity"])

plt.tight_layout()
plt.savefig("figure_5_2_mttd_comparison.png", dpi=300)
plt.show()