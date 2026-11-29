#!/usr/bin/env python3
"""plot_scenario1.py: Generates publication-ready comparative latency plots."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Load your JMeter CSV files
df_reactive = pd.read_csv("./finalexp007-output/Reactive-FinalExp006-20261103-170540.csv")
df_proactive = pd.read_csv("./finalexp007-output/Proactive-FinalExp006-20261103-171852.csv")


def prepare_data(df):
    df = df.copy()
    start_time = df["timeStamp"].min()
    df["relative_time_sec"] = (df["timeStamp"] - start_time) / 1000.0
    return df


df_r = prepare_data(df_reactive)
df_p = prepare_data(df_proactive)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 7), sharex=True, sharey=True)

# ----------------- PLOT 1: REACTIVE -----------------
ax1.scatter(
    df_r["relative_time_sec"],
    df_r["elapsed"],
    c=np.where(df_r["success"], "#2ca02c", "#d62728"),
    alpha=0.6,
    s=15,
    label="Requests (Green: 200 OK, Red: 503)",
)

# Highlight Fault & Trip Timelines (240s = 04:00 mark)
ax1.axvline(
    x=240, color="black", linestyle="--", linewidth=1.5, label="Stage 2 Inject"
)
ax1.axvline(
    x=260,
    color="blue",
    linestyle="-.",
    linewidth=1.5,
    label="CB Tripped (MTTD: 20s)",
)
ax1.axvspan(
    260, 330, color="red", alpha=0.1, label="Circuit Breaker OPEN State"
)

ax1.set_title(
    "(a) Reactive Baseline: Resilience4j Static Window (MTTD = 20.0s)",
    fontsize=12,
    fontweight="bold",
)
ax1.set_ylabel("Client Latency (ms)", fontsize=11)
ax1.grid(True, linestyle=":", alpha=0.6)
ax1.legend(loc="upper left", fontsize=9)

# ----------------- PLOT 2: PROACTIVE -----------------
ax2.scatter(
    df_p["relative_time_sec"],
    df_p["elapsed"],
    c=np.where(df_p["success"], "#2ca02c", "#d62728"),
    alpha=0.6,
    s=15,
)

ax2.axvline(x=240, color="black", linestyle="--", linewidth=1.5)
ax2.axvline(
    x=252,
    color="purple",
    linestyle="-.",
    linewidth=1.5,
    label="Proactive Trip (MTTD: 12s)",
)
ax2.axvspan(
    252, 330, color="red", alpha=0.1, label="Circuit Breaker OPEN State"
)

ax2.set_title(
    "(b) Proposed: Proactive ML Advisory (MTTD = 12.0s, 40% Reduction)",
    fontsize=12,
    fontweight="bold",
)
ax2.set_xlabel("Elapsed Time (Seconds)", fontsize=11)
ax2.set_ylabel("Client Latency (ms)", fontsize=11)
ax2.grid(True, linestyle=":", alpha=0.6)
ax2.legend(loc="upper left", fontsize=9)

plt.tight_layout()
plt.savefig("figure_4_1_scenario7_comparison.png", dpi=300)
print("[*] Saved figure_4_1_scenario7_comparison.png")