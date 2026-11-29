#!/usr/bin/env python3
"""generate_three_figures.py Generates 3 separate high-resolution PNG charts for

Master's Thesis Chapter 4: - Figure 4.10: MTTD Comparison across Ingress
Scenarios (Q2) - Figure 4.11: 95th Percentile (P95) Tail Latency across All
Scenarios (Q1) - Figure 4.12: Upstream Peak Active Requests on order-service
(Q3)
"""

import matplotlib.pyplot as plt
import numpy as np

# Apply universal academic styling
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.size"] = 10
plt.rcParams["axes.edgecolor"] = "#333333"
plt.rcParams["axes.linewidth"] = 0.8


# ==============================================================================
# 1. FIGURE 4.10: Detection Speed (MTTD — Q2)
# ==============================================================================
def generate_figure_4_10():
    scenarios = [
        "Scenario 1:\nGradual Latency Creep\n(~3.5 RPS)",
        "Scenario 2:\nConcurrency Saturation\n(~36.5 RPS)",
        "Scenario 6:\nZero Lead-Time Fault\n(~8.2 RPS)",
    ]

    reactive = [20.00, 8.00, 6.00]
    proactive = [12.00, 6.00, 7.00]

    x = np.arange(len(scenarios))
    width = 0.32

    fig, ax = plt.subplots(figsize=(7.5, 5), dpi=300)

    rects1 = ax.bar(
        x - width / 2,
        reactive,
        width,
        label="Reactive Baseline (Resilience4j)",
        color="#4A90E2",
        edgecolor="#2C5E9E",
        linewidth=1,
    )
    rects2 = ax.bar(
        x + width / 2,
        proactive,
        width,
        label="Proactive Proposed (ML Gateway)",
        color="#50E3C2",
        edgecolor="#1FA88A",
        linewidth=1,
    )

    # Value labels on top of bars
    ax.bar_label(rects1, padding=4, fmt="%.1fs", fontweight="bold")
    ax.bar_label(rects2, padding=4, fmt="%.1fs", fontweight="bold")

    # Percentage change annotations
    ax.text(
        0,
        16.5,
        "-40.0% MTTD",
        ha="center",
        fontweight="bold",
        color="#C0392B",
        bbox=dict(
            boxstyle="round,pad=0.25", facecolor="#FDEDEC", edgecolor="#C0392B"
        ),
    )
    ax.text(
        1,
        5.0,
        "-25.0% MTTD",
        ha="center",
        fontweight="bold",
        color="#C0392B",
        bbox=dict(
            boxstyle="round,pad=0.25", facecolor="#FDEDEC", edgecolor="#C0392B"
        ),
    )
    ax.text(
        2,
        5.0,
        "Equivalent (+1.0s)",
        ha="center",
        fontweight="bold",
        color="#555555",
        bbox=dict(
            boxstyle="round,pad=0.25", facecolor="#F4F6F6", edgecolor="#7F8C8D"
        ),
    )

    ax.set_ylabel(
        "Mean Time to Detect / Trip (Seconds)", fontsize=11, fontweight="bold"
    )
    ax.set_title(
        "Detection Speed Comparison (MTTD — Q2)\nAcross Ingress Failure Scenarios",
        fontsize=12,
        fontweight="bold",
        pad=15,
    )
    ax.set_xticks(x)
    ax.set_xticklabels(scenarios, fontsize=9.5)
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
    output_filename = "./bar_charts/figure_4_4_1_MTTD.png"
    plt.savefig(output_filename, dpi=300)
    print(f"[✓] Saved: {output_filename}")
    plt.close()


# ==============================================================================
# 2. FIGURE 4.11: Tail Latency (P95 — Q1) Across All 7 Scenarios
# ==============================================================================
def generate_figure_4_11():
    scenarios = [
        "S1: Creep",
        "S2: Concurrency",
        "S3: Memory",
        "S4: CPU",
        "S5: Grey Fault",
        "S6: Zero Lead",
        "S7: Burst",
    ]

    reactive = [1017.00, 25.00, 82.30, 327.95, 1018.00, 1011.00, 243.00]
    proactive = [1015.00, 19.00, 109.50, 488.10, 1020.55, 1012.00, 417.00]

    x = np.arange(len(scenarios))
    width = 0.35

    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=300)

    rects1 = ax.bar(
        x - width / 2,
        reactive,
        width,
        label="Reactive Baseline (Resilience4j)",
        color="#4A90E2",
        edgecolor="#2C5E9E",
        linewidth=1,
    )
    rects2 = ax.bar(
        x + width / 2,
        proactive,
        width,
        label="Proactive Proposed (ML Gateway)",
        color="#50E3C2",
        edgecolor="#1FA88A",
        linewidth=1,
    )

    # Add 1000ms SLA Line
    ax.axhline(
        1000,
        color="#E74C3C",
        linestyle="--",
        linewidth=1.2,
        label="1000 ms SLA Duration Threshold",
    )

    # Bar labels
    ax.bar_label(rects1, padding=3, fmt="%.0f", fontsize=8, rotation=45)
    ax.bar_label(rects2, padding=3, fmt="%.0f", fontsize=8, rotation=45)

    # Highlight Scenario 2 (-24% cut)
    ax.annotate(
        "-24.0%\nTail Cut",
        xy=(1, 30),
        xytext=(1, 220),
        ha="center",
        fontweight="bold",
        color="#C0392B",
        arrowprops=dict(arrowstyle="->", color="#C0392B", lw=1.2),
        bbox=dict(
            boxstyle="round,pad=0.2", facecolor="#FDEDEC", edgecolor="#C0392B"
        ),
    )

    ax.set_ylabel(
        "95th Percentile Latency (Milliseconds)", fontsize=11, fontweight="bold"
    )
    ax.set_title(
        "95th Percentile (P95) Tail Latency Comparison (Q1)\nAcross All Benchmark Scenarios",
        fontsize=12,
        fontweight="bold",
        pad=15,
    )
    ax.set_xticks(x)
    ax.set_xticklabels(scenarios, fontsize=9.5)
    ax.set_ylim(0, 1250)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend(
        loc="upper right",
        frameon=True,
        facecolor="white",
        edgecolor="#CCCCCC",
        fontsize=9,
    )

    plt.tight_layout()
    output_filename = "./bar_charts/figure_4_4_2_p95_latency.png"
    plt.savefig(output_filename, dpi=300)
    print(f"[✓] Saved: {output_filename}")
    plt.close()


# ==============================================================================
# 3. FIGURE 4.12: Upstream Peak In-Flight Requests (Q3)
# ==============================================================================
def generate_figure_4_12():
    scenarios = [
        "S1: Creep",
        "S2: Concurrency",
        "S3: Memory",
        "S4: CPU",
        "S5: Grey Fault",
        "S6: Zero Lead",
        "S7: Burst",
    ]

    reactive = [6.0, 24.0, 2.0, 4.0, 9.0, 6.0, 10.0]
    proactive = [8.0, 29.0, 3.0, 3.0, 9.0, 6.0, 7.0]

    x = np.arange(len(scenarios))
    width = 0.35

    fig, ax = plt.subplots(figsize=(9, 5), dpi=300)

    rects1 = ax.bar(
        x - width / 2,
        reactive,
        width,
        label="Reactive Baseline",
        color="#4A90E2",
        edgecolor="#2C5E9E",
        linewidth=1,
    )
    rects2 = ax.bar(
        x + width / 2,
        proactive,
        width,
        label="Proactive Framework",
        color="#50E3C2",
        edgecolor="#1FA88A",
        linewidth=1,
    )

    # Value labels
    ax.bar_label(rects1, padding=3, fmt="%.0f", fontsize=8.5, fontweight="bold")
    ax.bar_label(rects2, padding=3, fmt="%.0f", fontsize=8.5, fontweight="bold")

    # Annotate Scenario 2 Saturated Queue
    ax.annotate(
        "Concurrency\nQueue Surge",
        xy=(1, 29),
        xytext=(1, 33),
        ha="center",
        fontweight="bold",
        color="#2C3E50",
        arrowprops=dict(arrowstyle="->", color="#2C3E50", lw=1),
        bbox=dict(
            boxstyle="round,pad=0.2", facecolor="#EAECEE", edgecolor="#BDC3C7"
        ),
    )

    ax.set_ylabel(
        "Peak In-Flight Active Requests", fontsize=11, fontweight="bold"
    )
    ax.set_title(
        "Upstream Peak In-Flight Active Requests on order-service (Q3)\nAcross All Benchmark Scenarios",
        fontsize=12,
        fontweight="bold",
        pad=15,
    )
    ax.set_xticks(x)
    ax.set_xticklabels(scenarios, fontsize=9.5)
    ax.set_ylim(0, 38)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend(
        loc="upper right",
        frameon=True,
        facecolor="white",
        edgecolor="#CCCCCC",
        fontsize=9,
    )

    plt.tight_layout()
    output_filename = "./bar_charts/figure_4_4_3_active_requests.png"
    plt.savefig(output_filename, dpi=300)
    print(f"[✓] Saved: {output_filename}")
    plt.close()


if __name__ == "__main__":
    generate_figure_4_10()
    generate_figure_4_11()
    generate_figure_4_12()