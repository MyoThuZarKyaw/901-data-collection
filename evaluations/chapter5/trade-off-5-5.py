#!/usr/bin/env python3
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(11, 7), dpi=300)

# CRITICAL FIX: Lock the coordinate frame between 0 and 1
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

# Box and Text Styles
font_label = {"fontsize": 9.5, "fontweight": "bold", "ha": "center", "va": "center"}
box_bad = dict(boxstyle="round,pad=0.6", facecolor="#ffebee", edgecolor="#c62828", linewidth=1.8)
box_good = dict(boxstyle="round,pad=0.6", facecolor="#e8f5e9", edgecolor="#2e7d32", linewidth=1.8)
box_daemon = dict(boxstyle="round,pad=0.6", facecolor="#e3f2fd", edgecolor="#1565c0", linewidth=1.8)
box_normal = dict(boxstyle="round,pad=0.6", facecolor="#f5f5f5", edgecolor="#616161", linewidth=1.2)

# ================= 1. SYNCHRONOUS INLINE MODEL (TOP) =================
ax.text(0.04, 0.93, "(A) Synchronous Inline Inspection (Latency Penalty)", 
        fontsize=11, fontweight="bold", color="#c62828", va="center")

# Nodes A
ax.text(0.12, 0.80, "Client\nRequest", font_label, bbox=box_normal)
ax.text(0.50, 0.80, "API Gateway Filter\n(Prometheus Query + ML Inference:\nMedian Cycle = 420.54 ms)", 
        font_label, bbox=box_bad)
ax.text(0.88, 0.80, "Downstream\nServices", font_label, bbox=box_normal)

# Arrows A
ax.annotate("", xy=(0.31, 0.80), xytext=(0.18, 0.80),
            arrowprops=dict(arrowstyle="->", lw=1.8, color="#c62828"))
ax.annotate("", xy=(0.81, 0.80), xytext=(0.69, 0.80),
            arrowprops=dict(arrowstyle="->", lw=1.8, color="#c62828"))

ax.text(0.50, 0.69, "Direct Latency Added to EVERY User Request: +420.54 ms (Unacceptable Overhead)", 
        fontsize=9, fontweight="bold", color="#c62828", ha="center", va="center")

# Dotted Divider Line
ax.plot([0.04, 0.96], [0.59, 0.59], color="#9e9e9e", linestyle="--", lw=1.2)

# ================= 2. PROPOSED OUT-OF-BAND ARCHITECTURE (BOTTOM) =================
ax.text(0.04, 0.53, "(B) Proposed Out-of-Band Advisory Architecture (Zero Latency Penalty)", 
        fontsize=11, fontweight="bold", color="#2e7d32", va="center")

# Client Path Nodes
ax.text(0.12, 0.40, "Client\nRequest", font_label, bbox=box_normal)
ax.text(0.50, 0.40, "API Gateway\n(Reads Local In-Memory Boolean Flag:\n< 0.001 ms)", 
        font_label, bbox=box_good)
ax.text(0.88, 0.40, "Downstream\nServices", font_label, bbox=box_normal)

# Client Path Arrows
ax.annotate("", xy=(0.33, 0.40), xytext=(0.18, 0.40),
            arrowprops=dict(arrowstyle="->", lw=2.0, color="#2e7d32"))
ax.text(0.25, 0.43, "0.00 ms Added", fontsize=8.5, fontweight="bold", color="#2e7d32", ha="center")

ax.annotate("", xy=(0.81, 0.40), xytext=(0.67, 0.40),
            arrowprops=dict(arrowstyle="->", lw=2.0, color="#2e7d32"))
ax.text(0.74, 0.43, "Native Speed", fontsize=8.5, fontweight="bold", color="#2e7d32", ha="center")

# Out-of-band Control Loop Nodes
ax.text(0.12, 0.15, "Prometheus\nMetrics", font_label, bbox=box_normal)
ax.text(0.50, 0.15, "Advisory Service (Daemon)\n[Out-of-band Cycle: 420.54 ms]\n(Feature Extraction + RF Inference)", 
        font_label, bbox=box_daemon)
ax.text(0.88, 0.15, "Redis Pub/Sub\n(< 2.0 ms)", font_label, bbox=box_normal)

# Out-of-band Arrows
ax.annotate("", xy=(0.30, 0.15), xytext=(0.18, 0.15),
            arrowprops=dict(arrowstyle="->", lw=1.5, color="#1565c0"))
ax.text(0.24, 0.18, "Async Scrape", fontsize=8, color="#1565c0", ha="center")

ax.annotate("", xy=(0.81, 0.15), xytext=(0.70, 0.15),
            arrowprops=dict(arrowstyle="->", lw=1.5, color="#1565c0"))
ax.text(0.75, 0.18, "Publish Alert", fontsize=8, color="#1565c0", ha="center")

# Upward Feedback Loop from Redis to Gateway
ax.annotate("", xy=(0.60, 0.33), xytext=(0.88, 0.22),
            arrowprops=dict(arrowstyle="->", lw=1.6, color="#1565c0", linestyle=":", connectionstyle="arc3,rad=-0.25"))
ax.text(0.82, 0.28, "State Mutation Alert\n(Only on Degradation)", 
        fontsize=8, fontweight="bold", color="#1565c0", ha="center")

# Save outputs
plt.savefig("figure_5_5_overhead_architecture.png", dpi=300, bbox_inches="tight")
plt.savefig("figure_5_5_overhead_architecture.pdf", bbox_inches="tight")
print("[✓] Successfully generated 'figure_5_5_overhead_architecture.png' and 'figure_5_5_overhead_architecture.pdf'!")
plt.show()