"""Plot Delta-T and sensor temperatures over time from a Cool4All thermal log CSV.

Usage:
    python tools/plot_thermal_log.py data/test_log_template.csv
    python tools/plot_thermal_log.py data/run_001_v0.csv --output plots/run_001_v0.png
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import pandas as pd

REQUIRED_COLUMNS = [
    "timestamp_iso",
    "stage",
    "ambient_c",
    "reservoir_c",
    "block_out_c",
    "bed_surface_c",
    "voltage_v",
    "current_a",
    "notes",
]


def load_log(csv_path: Path) -> pd.DataFrame:
    """Load and validate a Cool4All test log CSV."""
    df = pd.read_csv(csv_path)
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required column(s): {', '.join(missing)}")

    if df.empty:
        raise ValueError(
            f"{csv_path} contains only headers (no measured rows yet). "
            "Record real test data before plotting."
        )

    df["timestamp"] = pd.to_datetime(df["timestamp_iso"], errors="coerce")
    if df["timestamp"].isna().all():
        raise ValueError("Could not parse any valid ISO-8601 values in 'timestamp_iso'.")

    for col in ("ambient_c", "reservoir_c", "block_out_c", "bed_surface_c", "voltage_v", "current_a"):
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["timestamp"]).sort_values("timestamp").reset_index(drop=True)
    t0 = df["timestamp"].iloc[0]
    df["elapsed_min"] = (df["timestamp"] - t0).dt.total_seconds() / 60.0

    # Positive Delta-T means cooled BELOW ambient temperature.
    df["delta_t_reservoir_c"] = df["ambient_c"] - df["reservoir_c"]
    df["delta_t_block_out_c"] = df["ambient_c"] - df["block_out_c"]
    df["delta_t_bed_c"] = df["ambient_c"] - df["bed_surface_c"]
    return df


def plot_log(df: pd.DataFrame, title: str, output_path: Path | None) -> None:
    """Generate a two-panel temperature and Delta-T plot."""
    fig, (ax_temp, ax_dt) = plt.subplots(2, 1, figsize=(10, 7), sharex=True)

    # Top panel: absolute temperatures
    for col, label in [
        ("ambient_c", "Ambient Air (°C)"),
        ("reservoir_c", "Reservoir Water (°C)"),
        ("block_out_c", "Block Outlet (°C)"),
        ("bed_surface_c", "Bed Surface (°C)"),
    ]:
        if df[col].notna().any():
            ax_temp.plot(df["elapsed_min"], df[col], marker="o", markersize=3, label=label)

    ax_temp.set_ylabel("Temperature (°C)")
    ax_temp.set_title(title)
    ax_temp.grid(True, linestyle="--", alpha=0.4)
    ax_temp.legend(loc="best")

    # Bottom panel: cooling drop below ambient (Delta-T)
    for col, label in [
        ("delta_t_reservoir_c", "ΔT Reservoir (Ambient − Reservoir)"),
        ("delta_t_block_out_c", "ΔT Block Out (Ambient − Block Out)"),
        ("delta_t_bed_c", "ΔT Bed Surface (Ambient − Bed)"),
    ]:
        if df[col].notna().any():
            ax_dt.plot(df["elapsed_min"], df[col], marker="s", markersize=3, label=label)

    ax_dt.axhline(0.0, color="#64748b", linewidth=1.0, linestyle=":")
    ax_dt.set_xlabel("Elapsed Time (minutes)")
    ax_dt.set_ylabel("ΔT Below Ambient (°C)")
    ax_dt.grid(True, linestyle="--", alpha=0.4)
    ax_dt.legend(loc="best")

    fig.tight_layout()

    if output_path is not None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output_path, dpi=150)
        print(f"Saved plot to {output_path}")
    else:
        plt.show()


def main() -> int:
    parser = argparse.ArgumentParser(description="Plot Cool4All thermal test log CSV.")
    parser.add_argument("csv_path", type=Path, help="Path to thermal test log CSV.")
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        default=None,
        help="Optional PNG output path (shows interactive window if omitted).",
    )
    parser.add_argument(
        "--title",
        type=str,
        default="Cool4All Thermal Run — Temperature & ΔT vs Time",
        help="Plot title.",
    )
    args = parser.parse_args()

    if not args.csv_path.exists():
        print(f"Error: file not found: {args.csv_path}", file=sys.stderr)
        return 1

    try:
        df = load_log(args.csv_path)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    plot_log(df, title=args.title, output_path=args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
