from pathlib import Path
import argparse
import pandas as pd
import matplotlib.pyplot as plt

def load_data(csv_path: Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    cols = {c.lower(): c for c in df.columns}
    time_col = cols.get("timestamp") or cols.get("datetime") or cols.get("time") or list(df.columns)[0]
    value_col = cols.get("value") or cols.get("y") or list(df.columns)[1]

    df[time_col] = pd.to_datetime(df[time_col])
    df = df.sort_values(time_col).reset_index(drop=True)
    return df.rename(columns={time_col: "timestamp", value_col: "value"})

def plot_and_save(df: pd.DataFrame, out_path: Path, title: str | None = None):
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df["timestamp"], df["value"])
    ax.set_xlabel("Time")
    ax.set_ylabel("Value")
    if title:
        ax.set_title(title)
    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True, help="Path to the time-series CSV")
    ap.add_argument("--out", default="reports/figures/timeseries.png", help="Output image path")
    ap.add_argument("--title", default=None, help="Plot title")
    args = ap.parse_args()

    df = load_data(Path(args.csv))
    plot_and_save(df, Path(args.out), args.title)

if __name__ == "__main__":
    main()