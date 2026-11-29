#!/usr/bin/env python3
import matplotlib.pyplot as plt
import numpy as np

# Set aesthetic style
plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
fig, ax1 = plt.subplots(figsize=(9, 4.8), dpi=300)

time_s = np.array([0, 4, 8, 12, 16, 20, 25, 30])

# Proactive Model Confidence Progression
inv_conf = np.array([0.55, 0.68, 0.74, 0.755, 0.76, 0.75, 0.74, 0.72]) * 100
order_conf = np.array([0.10, 0.15, 0.35, 0.618, 0.84, 0.945, 0.965, 0.95]) * 100

# Reactive Error Rate (%)
reactive_err = np.array([0.0, 0.1, 0.25, 0.38, 0.38, 0.38, 0.38, 0.38])

# Plot Proactive Degradation Confidence (Primary Axis)
line1 = ax1.plot(time_s, inv_conf, color="#e65100", marker="o", linewidth=2.5, 
                 label="inventory-service (Target) - ML Confidence")[0]
line2 = ax1.plot(time_s, order_conf, color="#2e7d32", marker="s", linewidth=2.5, 
                 label="order-service (Caller) - ML Contagion Confidence")[0]

ax1.set_xlabel("Elapsed Time after CPU Assault Injected (seconds)", fontsize=11, fontweight="bold")
ax1.set_ylabel("Proactive Degradation Confidence (%)", fontsize=11, fontweight="bold")
ax1.set_ylim(0, 105)

# Plot Reactive Failure Rate (Secondary Axis)
ax2 = ax1.twinx()
line3 = ax2.plot(time_s, reactive_err, color="#c62828", linestyle="--", linewidth=2.0, 
                 label="Reactive Error Rate (Observed: 0.38%)")[0]
ax2.axhline(y=50, color="#b71c1c", linestyle=":", linewidth=1.8, label="Reactive Trip Threshold (50%)")
ax2.set_ylabel("Reactive HTTP Error Rate (%)", fontsize=11, fontweight="bold", color="#c62828")
ax2.set_ylim(0, 60)
ax2.grid(False)

# Highlight Contagion Hop
ax1.annotate("T = 0s: Downstream Victim\nDetected (75.5% Conf)", 
             xy=(12, 75.5), xytext=(2, 85),
             arrowprops=dict(facecolor="#e65100", shrink=0.08, width=1.5, headwidth=6),
             fontsize=9, fontweight="bold", color="#e65100")

ax1.annotate("T = 12s: Upstream Contagion\nTracked (96.5% Conf)", 
             xy=(25, 96.5), xytext=(15, 55),
             arrowprops=dict(facecolor="#2e7d32", shrink=0.08, width=1.5, headwidth=6),
             fontsize=9, fontweight="bold", color="#2e7d32")

# Title and Legend
plt.title("Scenario 4: Multi-Hop Contagion Tracking vs. Reactive Baseline Blindness", 
          fontsize=12, fontweight="bold", pad=12)

lines = [line1, line2, line3]
labels = [l.get_label() for l in lines]
ax1.legend(lines, labels, loc="lower right", frameon=True, fontsize=9)

plt.tight_layout()
plt.savefig("rq3_cascading_contagion.png", dpi=300)
plt.show()