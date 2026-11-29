#!/usr/bin/env python3
import matplotlib.patches as patches
import matplotlib.pyplot as plt

# Setup figure canvas
fig, ax = plt.subplots(figsize=(12, 6.5), dpi=300)
ax.set_xlim(0, 12)
ax.set_ylim(0, 7)
ax.axis("off")

# Color Palette (Academic / Clean)
COLOR_DATA_PLANE = "#E0F2FE"  # Light Blue
BORDER_DATA_PLANE = "#0284C7"  # Sky Blue
COLOR_CONTROL_PLANE = "#FEF3C7"  # Soft Amber
BORDER_CONTROL_PLANE = "#D97706"  # Dark Amber
COLOR_BOX_BG = "#FFFFFF"
TEXT_DARK = "#1E293B"
TEXT_MUTED = "#64748B"
ARROW_COLOR = "#334155"

# --- 1. Background Shading / Swimlanes ---
# Data Plane (Synchronous)
rect_data = patches.FancyBboxPatch(
    (0.4, 3.8),
    11.2,
    2.8,
    boxstyle="round,pad=0.2",
    facecolor=COLOR_DATA_PLANE,
    edgecolor=BORDER_DATA_PLANE,
    linewidth=1.5,
    linestyle="--",
    alpha=0.6,
)
ax.add_patch(rect_data)
ax.text(
    0.7,
    6.3,
    "SYNCHRONOUS DATA PLANE (Client Request Path: 0.00 ms Added)",
    fontsize=11,
    fontweight="bold",
    color="#0369A1",
)

# Control Plane (Out-of-Band)
rect_ctrl = patches.FancyBboxPatch(
    (0.4, 0.4),
    11.2,
    3.0,
    boxstyle="round,pad=0.2",
    facecolor=COLOR_CONTROL_PLANE,
    edgecolor=BORDER_CONTROL_PLANE,
    linewidth=1.5,
    linestyle="--",
    alpha=0.6,
)
ax.add_patch(rect_ctrl)
ax.text(
    0.7,
    3.1,
    "ASYNCHRONOUS CONTROL PLANE (Out-of-Band Advisory Feedback Loop)",
    fontsize=11,
    fontweight="bold",
    color="#B45309",
)


# --- Helper Function for Clean Nodes ---
def draw_node(x, y, w, h, title, subtitle="", edge_color="#64748B"):
    box = patches.FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle="round,pad=0.15",
        facecolor=COLOR_BOX_BG,
        edgecolor=edge_color,
        linewidth=2,
    )
    ax.add_patch(box)
    if subtitle:
        ax.text(
            x,
            y + 0.15,
            title,
            fontsize=10,
            fontweight="bold",
            color=TEXT_DARK,
            ha="center",
            va="center",
        )
        ax.text(
            x,
            y - 0.22,
            subtitle,
            fontsize=8,
            color=TEXT_MUTED,
            ha="center",
            va="center",
        )
    else:
        ax.text(
            x,
            y,
            title,
            fontsize=10,
            fontweight="bold",
            color=TEXT_DARK,
            ha="center",
            va="center",
        )


# --- 2. Synchronous Nodes (Data Plane) ---
draw_node(1.8, 5.0, 1.8, 1.0, "Client / JMeter", "Workload Generator")
draw_node(
    5.8,
    5.0,
    2.8,
    1.2,
    "API Gateway / Order Svc",
    "In-Memory State Check\n(< 0.001 ms)",
    edge_color="#0284C7",
)
draw_node(
    10.0, 5.0, 2.2, 1.0, "Downstream Services", "inventory / payment", "#0284C7"
)

# --- 3. Out-of-Band Nodes (Control Plane) ---
draw_node(
    10.0, 1.8, 2.2, 1.0, "Prometheus Engine", "Scrapes metrics (2s)", "#D97706"
)
draw_node(
    5.8,
    1.8,
    3.0,
    1.2,
    "ML Advisory Daemon",
    "Random Forest Inference\nP50: 28.4ms | P95: 42.1ms",
    "#D97706",
)
draw_node(
    2.2, 1.8, 2.0, 1.0, "Redis Pub/Sub", "Transit Delay: 1.2 ms", "#D97706"
)


# --- Helper for Arrows ---
def draw_arrow(
    x1, y1, x2, y2, label="", rad=0.0, color=ARROW_COLOR, ls="solid"
):
    ax.annotate(
        "",
        xy=(x2, y2),
        xytext=(x1, y1),
        arrowprops=dict(
            arrowstyle="-|>",
            color=color,
            lw=1.8,
            linestyle=ls,
            mutation_scale=14,
            connectionstyle=f"arc3,rad={rad}",
        ),
    )
    if label:
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        ax.text(
            mid_x,
            mid_y + 0.18,
            label,
            fontsize=8,
            fontweight="semibold",
            color=color,
            ha="center",
            va="center",
            bbox=dict(
                boxstyle="round,pad=0.2",
                facecolor="#FFFFFF",
                edgecolor="none",
                alpha=0.85,
            ),
        )


# --- 4. Arrows & Connections ---
# Synchronous Path (Left to Right)
draw_arrow(2.7, 5.0, 4.4, 5.0, "HTTP Request")
draw_arrow(7.2, 5.0, 8.9, 5.0, "Forward (If CLOSED)")

# Downstream Metrics Pull (Top to Bottom)
draw_arrow(10.0, 4.5, 10.0, 2.3, "Otel Metrics Scrape", color="#64748B")

# Control Loop Flow (Right to Left on Bottom)
draw_arrow(8.9, 1.8, 7.3, 1.8, "Range Query (1s)")
draw_arrow(4.3, 1.8, 3.2, 1.8, "Publish Alert")

# Feedback Loop (Bottom to Top: Redis -> Gateway)
draw_arrow(
    2.2,
    2.3,
    5.0,
    4.4,
    label="Mutate State -> OPEN",
    rad=-0.15,
    color="#DC2626",
)

# Figure Title and Border
plt.title(
    "Decoupled Out-of-Band ML Advisory Control Loop vs. Synchronous Request Path",
    fontsize=12,
    fontweight="bold",
    pad=15,
    color=TEXT_DARK,
)

plt.tight_layout()
plt.savefig("./patches_plots/computational_trade_off.png", dpi=300, bbox_inches="tight")
# plt.savefig("./patches_plots/figure_4_10_control_loop.pdf", bbox_inches="tight")
print("[✓] Successfully saved Figure 4.10 as PNG!")
plt.show()