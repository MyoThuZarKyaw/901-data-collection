#!/usr/bin/env python3
"""generate_plots.py: Generates publication-ready comparative latency plots

for all 7 Master's Thesis scenarios (Reactive vs. Proactive).
Usage:
    python generate_plots.py --scenario 1
    python generate_plots.py --all
"""

import argparse
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ==============================================================================
# CONFIGURATION MATRIX FOR ALL 7 SCENARIOS
# ==============================================================================
SCENARIOS = {
    1: {
        "title": "Scenario 1: Gradual Latency Creep (FinalExp001)",
        "output_png": "./plot_charts/figure_4_1_scenario1_comparison.png",
        "reactive_csv": "./finalexp001-output/Reactive-FinalExp001-20261101-173549.csv",
        "proactive_csv": "./finalexp001-output/Proactive-FinalExp001-20261101-174926.csv",
        "fault_inject_sec": 240,  # Stage 2 critical latency at 04:00
        "fault_off_sec": 330,  # Assault disabled at 05:30
        "fault_label": "Stage 2 Inject (>1000ms)",
        "r_trip_sec": 260,  # 240s + 20s MTTD
        "r_mttd_label": "CB Tripped (MTTD: 20.0s)",
        "p_trip_sec": 252,  # 240s + 12s MTTD
        "p_mttd_label": "Proactive Trip (MTTD: 12.0s, -40%)",
        "log_scale": False,
    },
    2: {
        "title": "Scenario 2: Thread Pool & Concurrency Saturation (FinalExp002)",
        "output_png": "./plot_charts/figure_4_2_scenario2_comparison.png",
        "reactive_csv": "./finalexp002-output/Reactive-FinalExp002-20261101-190902.csv",
        "proactive_csv": "./finalexp002-output/Proactive-FinalExp002-20261101-192824.csv",
        "fault_inject_sec": 120,  # Assault at 02:00
        "fault_off_sec": 210,  # Assault off at 03:30
        "fault_label": "Concurrency & Latency Assault",
        "r_trip_sec": 128,  # 120s + 8s MTTD
        "r_mttd_label": "CB Tripped (MTTD: 8.0s)",
        "p_trip_sec": 126,  # 120s + 6s MTTD
        "p_mttd_label": "Proactive Trip (MTTD: 6.0s, -25%)",
        "log_scale": False,
    },
    3: {
        "title": "Scenario 3: JVM Memory Pressure & GC Thrashing (FinalExp003)",
        "output_png": "./plot_charts/figure_4_3_scenario3_comparison.png",
        "reactive_csv": "./finalexp003-output/Reactive-FinalExp003-20261103-105246.csv",
        "proactive_csv": "./finalexp003-output/Proactive-FinalExp003-20261103-112432.csv",
        "fault_inject_sec": 120,  # Memory assault at 02:00
        "fault_off_sec": 360,  # Assault off at 06:00
        "fault_label": "Heap Memory Assault (85%)",
        "r_trip_sec": None,  # Did not trip
        "r_mttd_label": "Did NOT Trip (100% 200 OK)",
        "p_trip_sec": None,  # Did not trip
        "p_mttd_label": "Did NOT Trip (State: Degraded Alerted)",
        "log_scale": False,
    },
    4: {
        "title": "Scenario 4: CPU Core Starvation (FinalExp004)",
        "output_png": "./plot_charts/figure_4_4_scenario4_comparison.png",
        "reactive_csv": "./finalexp004-output/Reactive-FinalExp004-20261103-135147.csv",
        "proactive_csv": "./finalexp004-output/Proactive-FinalExp004-20261103-140724.csv",
        "fault_inject_sec": 120,  # CPU assault at 02:00
        "fault_off_sec": 270,  # CPU assault off at 04:30
        "fault_label": "CPU Assault (>90%)",
        "r_trip_sec": None,  # Did not trip
        "r_mttd_label": "Did NOT Trip (Tail Injustice)",
        "p_trip_sec": None,  # Did not trip
        "p_mttd_label": "Did NOT Trip (Contagion Alerted: 96.5%)",
        "log_scale": True,  # Uses log scale to display 90s tail spikes clearly
    },
    5: {
        "title": "Scenario 5: Mixed Stress / Grey Failure (FinalExp005)",
        "output_png": "./plot_charts/figure_4_5_scenario5_comparison.png",
        "reactive_csv": "./finalexp005-output/Reactive-FinalExp005-20261103-145341.csv",
        "proactive_csv": "./finalexp005-output/Proactive-FinalExp005-20261106-221504.csv",
        "fault_inject_sec": 120,  # Mixed assault at 02:00
        "fault_off_sec": 270,  # Mixed assault off at 04:30
        "fault_label": "Grey Failure (Latency + ~33% Exceptions)",
        "r_trip_sec": None,  # Did not trip
        "r_mttd_label": "Did NOT Trip (22.9% errors < 50% threshold)",
        "p_trip_sec": None,  # Did not trip
        "p_mttd_label": "Did NOT Trip (Conf < 85% Availability Policy)",
        "log_scale": False,
    },
    6: {
        "title": "Scenario 6: Zero Lead-Time Fault / Negative Control (FinalExp006)",
        "output_png": "./plot_charts/figure_4_6_scenario6_comparison.png",
        "reactive_csv": "./finalexp006-output/Reactive-FinalExp006-20261103-160750.csv",
        "proactive_csv": "./finalexp006-output/Proactive-FinalExp006-20261103-162304.csv",
        "fault_inject_sec": 120,  # 100% exceptions at 02:00
        "fault_off_sec": 210,  # Exceptions off at 03:30
        "fault_label": "Instant 100% Exception Cliff",
        "r_trip_sec": 126,  # 120s + 6s MTTD
        "r_mttd_label": "CB Tripped (MTTD: 6.0s)",
        "p_trip_sec": 127,  # 120s + 7s MTTD
        "p_mttd_label": "Proactive Trip (MTTD: 7.0s, Parity)",
        "log_scale": False,
    },
    7: {
        "title": "Scenario 7: Healthy Burst Spike / Positive Control (FinalExp007)",
        "output_png": "./plot_charts/figure_4_7_scenario7_comparison.png",
        "reactive_csv": "./finalexp007-output/Reactive-FinalExp006-20261103-170540.csv",
        "proactive_csv": "./finalexp007-output/Proactive-FinalExp006-20261103-171852.csv",
        "fault_inject_sec": 120,  # Burst hits at 02:00
        "fault_off_sec": 180,  # Burst ends at 03:00
        "fault_label": "High-Load Burst Surge (~35-40 RPS)",
        "r_trip_sec": None,  # Did not trip
        "r_mttd_label": "Did NOT Trip (100% 200 OK)",
        "p_trip_sec": None,  # Did not trip
        "p_mttd_label": "Did NOT Trip (0 False Trips, 100% 200 OK)",
        "log_scale": False,
    },
}


def prepare_data(csv_path):
    """Loads JMeter CSV and extracts relative seconds, filtering out internal management calls."""
    if not os.path.exists(csv_path):
        print(f"[!] Warning: File not found: {csv_path}")
        return None

    df = pd.read_csv(csv_path)

    # Filter out internal Chaos Monkey management calls (only keep actual client calls)
    if "label" in df.columns:
        df = df[
            ~df["label"].str.contains(
                "Chaos|watchers|assaults", case=False, na=False
            )
        ]

    start_time = df["timeStamp"].min()
    df["relative_time_sec"] = (df["timeStamp"] - start_time) / 1000.0
    return df


def plot_scenario(s_id):
    cfg = SCENARIOS.get(s_id)
    if not cfg:
        print(f"[!] Invalid scenario ID: {s_id}")
        return

    print(f"\n[*] Generating Plot for {cfg['title']}...")
    df_r = prepare_data(cfg["reactive_csv"])
    df_p = prepare_data(cfg["proactive_csv"])

    if df_r is None or df_p is None:
        print(f"[!] Skipping Scenario {s_id} due to missing CSV files.")
        return

    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(12, 7.5), sharex=True, sharey=not cfg["log_scale"]
    )

    # ----------------- PLOT 1: REACTIVE BASELINE -----------------
    ax1.scatter(
        df_r["relative_time_sec"],
        df_r["elapsed"],
        c=np.where(df_r["success"], "#2ca02c", "#d62728"),
        alpha=0.6,
        s=16,
        label="Transactions (Green: 200 OK, Red: Failed/503)",
    )

    # Fault Onset and End Lines
    ax1.axvline(
        x=cfg["fault_inject_sec"],
        color="black",
        linestyle="--",
        linewidth=1.5,
        label=cfg["fault_label"],
    )
    ax1.axvline(
        x=cfg["fault_off_sec"],
        color="gray",
        linestyle=":",
        linewidth=1.2,
        label="Fault Deactivated",
    )

    # Trip Line & Open Span (if tripped)
    if cfg["r_trip_sec"] is not None:
        ax1.axvline(
            x=cfg["r_trip_sec"],
            color="blue",
            linestyle="-.",
            linewidth=1.6,
            label=cfg["r_mttd_label"],
        )
        ax1.axvspan(
            cfg["r_trip_sec"],
            cfg["fault_off_sec"],
            color="red",
            alpha=0.08,
            label="Circuit State: OPEN",
        )
    else:
        # Shaded region indicating the stress duration where the system remained CLOSED
        ax1.axvspan(
            cfg["fault_inject_sec"],
            cfg["fault_off_sec"],
            color="yellow",
            alpha=0.07,
            label="Active Stress Period (CB: CLOSED)",
        )

    ax1.set_title(
        f"(a) Reactive Baseline (Resilience4j) — {cfg['r_mttd_label']}",
        fontsize=11,
        fontweight="bold",
    )
    ax1.set_ylabel("Client Latency (ms)", fontsize=10)
    ax1.grid(True, linestyle=":", alpha=0.6)
    ax1.legend(loc="upper right", fontsize=8.5, framealpha=0.9)

    if cfg["log_scale"]:
        ax1.set_yscale("log")

    # ----------------- PLOT 2: PROACTIVE PROPOSED -----------------
    ax2.scatter(
        df_p["relative_time_sec"],
        df_p["elapsed"],
        c=np.where(df_p["success"], "#2ca02c", "#d62728"),
        alpha=0.6,
        s=16,
        label="Transactions (Green: 200 OK, Red: Failed/503)",
    )

    # Fault Onset and End Lines
    ax2.axvline(
        x=cfg["fault_inject_sec"], color="black", linestyle="--", linewidth=1.5
    )
    ax2.axvline(x=cfg["fault_off_sec"], color="gray", linestyle=":", linewidth=1.2)

    # Trip Line & Open Span (if tripped)
    if cfg["p_trip_sec"] is not None:
        ax2.axvline(
            x=cfg["p_trip_sec"],
            color="purple",
            linestyle="-.",
            linewidth=1.6,
            label=cfg["p_mttd_label"],
        )
        ax2.axvspan(
            cfg["p_trip_sec"],
            cfg["fault_off_sec"],
            color="red",
            alpha=0.08,
            label="Circuit State: OPEN",
        )
    else:
        ax2.axvspan(
            cfg["fault_inject_sec"],
            cfg["fault_off_sec"],
            color="yellow",
            alpha=0.07,
            label="Active Stress Period (CB: CLOSED)",
        )

    ax2.set_title(
        f"(b) Proposed ML Advisory Gateway — {cfg['p_mttd_label']}",
        fontsize=11,
        fontweight="bold",
    )
    ax2.set_xlabel("Elapsed Experiment Time (Seconds)", fontsize=10)
    ax2.set_ylabel("Client Latency (ms)", fontsize=10)
    ax2.grid(True, linestyle=":", alpha=0.6)
    ax2.legend(loc="upper right", fontsize=8.5, framealpha=0.9)

    if cfg["log_scale"]:
        ax2.set_yscale("log")

    plt.suptitle(cfg["title"], fontsize=13, fontweight="bold", y=0.995)
    plt.tight_layout()
    plt.savefig(cfg["output_png"], dpi=300)
    plt.close()
    print(f"[✓] Successfully generated and saved: {cfg['output_png']}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate publication-ready plots for thesis scenarios."
    )
    parser.add_argument(
        "--scenario",
        type=int,
        choices=range(1, 8),
        help="Scenario ID (1 to 7) to generate",
    )
    parser.add_argument(
        "--all", action="store_true", help="Generate plots for all 7 scenarios"
    )

    args = parser.parse_args()

    if args.all:
        for s in range(1, 8):
            plot_scenario(s)
    elif args.scenario:
        plot_scenario(args.scenario)
    else:
        print("Usage: python generate_plots.py --scenario <1-7> OR --all")


if __name__ == "__main__":
    main()