#!/usr/bin/env python3
"""plot_mttd_barchart.py.

Generates Figure 4.10 for Master's Thesis Chapter 4:
Direct side-by-side MTTD comparison across the tripping scenarios.
"""

import matplotlib.pyplot as plt
import numpy as np

# 1. Exact empirical data from your verified evaluation runs
scenarios = [
    "Scenario 1:\nGradual Latency Creep\n(~3.5 RPS)",
    "Scenario 2:\nConcurrency Saturation\n(~36.5 RPS)",
    "Scenario 6:\nZero Lead-Time Fault\n(~8.2 RPS)",
]

# Reactive values from Table 4.1, Table 4.2, Table 4.6
reactive_mttd = [20.00, 8.00, 6.00]

# Proactive values from Table 4.1, Table 4.2, Table 4.6
proactive_mttd = [12.00, 6.00, 7.00]

# 2. Plot Setup
x = np.arange(len(scenarios))
bar_width = 0.32

plt.figure(figsize=(8, 5), dpi=300)
ax = plt.subplot(111)

# 3. Draw Bars
bars_reactive = ax.bar(
    x - bar_width / 2,
    reactive_mttd,
    bar_width,
    label="Reactive Baseline (Resilience4j)",
    color="#4A90E2",
    edgecolor="#2C5E9E",
    linewidth=1.2,
)

bars_proactive = ax.bar(
    x + bar_width / 2,
    proactive_mttd,
    bar_width,
    label="Proactive Proposed (ML Gateway)",
    color="#50E3C2",
    edgecolor="#1FA88A",
    linewidth=1.2,
)

# 4. Add exact value labels on top of each bar
ax.bar_label(bars_reactive, padding=4, fmt="%.2fs", fontweight="bold")
ax.bar_label(bars_proactive, padding=4, fmt="%.2fs", fontweight="bold")

# 5. Add callout boxes for percentage changes
ax.annotate(
    "-40.0% MTTD",
    xy=(0, 16.5),
    ha="center",
    fontweight="bold",
    color="#C0392B",
    bbox=dict(
        boxstyle="round,pad=0.3",
        facecolor="#FADBD8",
        edgecolor="#C0392B",
        linewidth=1,
    ),
)
ax.annotate(
    "-25.0% MTTD",
    xy=(1, 5),
    ha="center",
    fontweight="bold",
    color="#C0392B",
    bbox=dict(
        boxstyle="round,pad=0.3",
        facecolor="#FADBD8",
        edgecolor="#C0392B",
        linewidth=1,
    ),
)
ax.annotate(
    "Parity (+1.0s)",
    xy=(2, 5),
    ha="center",
    fontweight="bold",
    color="#555555",
    bbox=dict(
        boxstyle="round,pad=0.3",
        facecolor="#EAECEE",
        edgecolor="#7F8C8D",
        linewidth=1,
    ),
)

# 6. Formatting & Academic Styling
ax.set_ylabel(
    "Mean Time to Detect / Trip (Seconds)", fontsize=11, fontweight="bold"
)
ax.set_title(
    "Detection Speed Comparison (MTTD — Q2)\nAcross Fault Ingress Scenarios",
    fontsize=12,
    fontweight="bold",
    pad=15,
)
ax.set_xticks(x)
ax.set_xticklabels(scenarios, fontsize=10)
ax.set_ylim(0, 24)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend(
    loc="upper right",
    frameon=True,
    facecolor="white",
    edgecolor="#CCCCCC",
    fontsize=9.5,
)

plt.tight_layout()

# 7. Save High-Res Image
output_file = "figure_4_10_mttd_comparison.png"
plt.savefig(output_file, dpi=300)
print(f"[✓] Successfully generated and saved: {output_file}")
plt.show()