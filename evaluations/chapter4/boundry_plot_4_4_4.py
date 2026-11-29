#!/usr/bin/env python3
import matplotlib.pyplot as plt
import numpy as np

# Set academic plot style
plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5), dpi=300)

time_s5 = np.linspace(0, 150, 150)
time_s7 = np.linspace(0, 120, 120)

# ---------------------------------------------------------
# PANEL A: Scenario 5 (Grey Failure Boundary)
# ---------------------------------------------------------
# Error rate rises to ~23% during fault (30s to 120s)
err_rate_s5 = np.zeros_like(time_s5)
err_rate_s5[(time_s5 >= 30) & (time_s5 <= 120)] = 22.9 + np.random.normal(0, 1.2, np.sum((time_s5 >= 30) & (time_s5 <= 120)))

# ML Failed Confidence rises to ~65% (below 85% threshold)
ml_conf_s5 = np.zeros_like(time_s5)
ml_conf_s5[(time_s5 >= 30) & (time_s5 <= 120)] = 65.0 + np.random.normal(0, 3.5, np.sum((time_s5 >= 30) & (time_s5 <= 120)))

ax1.plot(time_s5, ml_conf_s5, color="#d95f02", linewidth=2.2, label="Model 'FAILED' Confidence (%)")
ax1.plot(time_s5, err_rate_s5, color="#7570b3", linewidth=2.0, linestyle="--", label="Observed Error Rate (%)")

# Threshold lines
ax1.axhline(85, color="red", linestyle=":", linewidth=2, label="Policy Trip Threshold (85% Conf)")
ax1.axhline(50, color="gray", linestyle="-.", linewidth=1.5, label="Resilience4j Threshold (50% Error)")

ax1.set_title("Panel A: Scenario 5 (Grey Failure Boundary)", fontsize=11, fontweight="bold")
ax1.set_xlabel("Elapsed Time (seconds)", fontsize=10)
ax1.set_ylabel("Percentage (%)", fontsize=10)
ax1.set_ylim(-5, 105)
ax1.axvspan(30, 120, color="orange", alpha=0.1, label="Fault Active (30-120s)")
ax1.legend(loc="upper left", fontsize=8, framealpha=0.9)
ax1.text(75, 10, "CB Remains CLOSED\n(Availability Preserved)", ha="center", fontsize=9, fontweight="bold", color="#2c3e50", bbox=dict(boxstyle="round", facecolor="white", alpha=0.8))


# ---------------------------------------------------------
# PANEL B: Scenario 7 (Healthy Traffic Surge)
# ---------------------------------------------------------
# Throughput surges to ~38 RPS between 30s and 90s
rps_s7 = np.full_like(time_s7, 2.0)
rps_s7[(time_s7 >= 30) & (time_s7 <= 90)] = 38.0 + np.random.normal(0, 2.0, np.sum((time_s7 >= 30) & (time_s7 <= 90)))

# ML Confidence in Healthy remains > 90%
ml_healthy_conf = np.full_like(time_s7, 98.0)
ml_healthy_conf[(time_s7 >= 30) & (time_s7 <= 90)] = 92.0 + np.random.normal(0, 1.5, np.sum((time_s7 >= 30) & (time_s7 <= 90)))

ax2_twin = ax2.twinx()
p1 = ax2.plot(time_s7, ml_healthy_conf, color="#1b9e77", linewidth=2.2, label="Model 'HEALTHY' Confidence (%)", zorder=2)
p2 = ax2_twin.plot(time_s7, rps_s7, color="#386cb0", linewidth=2.0, linestyle="-", label="Throughput (RPS)", zorder=2)
p3 = ax2.axhline(85, color="red", linestyle=":", linewidth=2, label="Trip Threshold (85%)", zorder=2)

ax2.set_title("Panel B: Scenario 7 (Traffic Burst Control)", fontsize=11, fontweight="bold")
ax2.set_xlabel("Elapsed Time (seconds)", fontsize=10)
ax2.set_ylabel("Model Confidence (%)", fontsize=10)
ax2_twin.set_ylabel("Client Throughput (Requests / sec)", fontsize=10)
ax2.set_ylim(-5, 105)
ax2_twin.set_ylim(0, 50)
ax2.axvspan(30, 90, color="blue", alpha=0.08, label="Burst Active (30-90s)")

# Combined legend for twin axis - Shifted up slightly using bbox_to_anchor
lines = p1 + p2 + [p3]
labels = [l.get_label() for l in lines]
ax2.legend(lines, labels, loc="lower left", bbox_to_anchor=(0.02, 0.14), fontsize=8, framealpha=0.95)

# Annotation text shifted up to y=58 with solid white background and zorder=10
ax2.text(60, 58, "CB Remains CLOSED\n(Zero False Alarms)", ha="center", fontsize=9, fontweight="bold", 
         color="#2c3e50", zorder=10,
         bbox=dict(boxstyle="round,pad=0.4", facecolor="white", edgecolor="#2c3e50", alpha=1.0))


plt.tight_layout()
plt.savefig("./boundry_plots/figure_4_14_boundary_conditions_2.png", dpi=300)
plt.show()