import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

def load_data(path):
    df = pd.read_csv(path)
    return df

def clean_data(df):
    if "date" not in df.columns:
        raise ValueError("date column missing")
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])
    numeric_cols = []
    for col in ["temperature", "rainfall", "humidity"]:
        if col in df.columns:
            numeric_cols.append(col)
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=numeric_cols)
    df = df.sort_values("date")
    df = df.set_index("date")
    return df

def compute_statistics(df):
    daily_stats = df.resample("D").agg(
        {
            "temperature": ["mean", "min", "max", "std"],
            "rainfall": "sum",
            "humidity": "mean"
        }
    )
    monthly_stats = df.resample("M").agg(
        {
            "temperature": ["mean", "min", "max", "std"],
            "rainfall": "sum",
            "humidity": "mean"
        }
    )
    yearly_stats = df.resample("Y").agg(
        {
            "temperature": ["mean", "min", "max", "std"],
            "rainfall": "sum",
            "humidity": "mean"
        }
    )
    return daily_stats, monthly_stats, yearly_stats

def add_season_column(df):
    month = df.index.month
    season = []
    for m in month:
        if m in [12, 1, 2]:
            season.append("Winter")
        elif m in [3, 4, 5]:
            season.append("Summer")
        elif m in [6, 7, 8, 9]:
            season.append("Monsoon")
        else:
            season.append("Post-monsoon")
    df_season = df.copy()
    df_season["season"] = season
    return df_season

def group_by_season(df_season):
    grouped = df_season.groupby("season").agg(
        {
            "temperature": ["mean", "min", "max"],
            "rainfall": "sum",
            "humidity": "mean"
        }
    )
    return grouped

def ensure_plot_folder(path):
    path.mkdir(parents=True, exist_ok=True)

def plot_daily_temperature(df, plots_path):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df.index, df["temperature"])
    ax.set_title("Daily Temperature Trend")
    ax.set_xlabel("Date")
    ax.set_ylabel("Temperature")
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(plots_path / "daily_temperature_trend.png")
    plt.close(fig)

def plot_monthly_rainfall(monthly_stats, plots_path):
    rainfall = monthly_stats["rainfall"]["sum"]
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(rainfall.index.strftime("%Y-%m"), rainfall.values)
    ax.set_title("Monthly Rainfall Totals")
    ax.set_xlabel("Month")
    ax.set_ylabel("Rainfall")
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(plots_path / "monthly_rainfall_totals.png")
    plt.close(fig)

def plot_humidity_vs_temperature(df, plots_path):
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(df["temperature"], df["humidity"])
    ax.set_title("Humidity vs Temperature")
    ax.set_xlabel("Temperature")
    ax.set_ylabel("Humidity")
    fig.tight_layout()
    fig.savefig(plots_path / "humidity_vs_temperature.png")
    plt.close(fig)

def plot_combined_figure(df, monthly_stats, plots_path):
    rainfall = monthly_stats["rainfall"]["sum"]
    fig, axes = plt.subplots(2, 1, figsize=(10, 8))
    axes[0].plot(df.index, df["temperature"])
    axes[0].set_title("Daily Temperature Trend")
    axes[0].set_xlabel("Date")
    axes[0].set_ylabel("Temperature")
    axes[1].bar(rainfall.index.strftime("%Y-%m"), rainfall.values)
    axes[1].set_title("Monthly Rainfall Totals")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Rainfall")
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(plots_path / "combined_temperature_rainfall.png")
    plt.close(fig)

def export_cleaned_data(df, path):
    df.to_csv(path, index=True)

def export_statistics(daily_stats, monthly_stats, yearly_stats, stats_path):
    daily_stats.to_csv(stats_path / "daily_statistics.csv")
    monthly_stats.to_csv(stats_path / "monthly_statistics.csv")
    yearly_stats.to_csv(stats_path / "yearly_statistics.csv")

def main():
    base_path = Path(".")
    data_path = base_path / "data"
    plots_path = base_path / "plots"
    stats_path = base_path / "data"
    ensure_plot_folder(plots_path)
    raw_file = data_path / "weather_raw.csv"
    df_raw = load_data(raw_file)
    df_clean = clean_data(df_raw)
    df_with_season = add_season_column(df_clean)
    daily_stats, monthly_stats, yearly_stats = compute_statistics(df_clean)
    season_stats = group_by_season(df_with_season)
    export_cleaned_data(df_clean, data_path / "weather_cleaned.csv")
    export_statistics(daily_stats, monthly_stats, yearly_stats, stats_path)
    daily_stats.to_csv(data_path / "daily_stats.csv")
    monthly_stats.to_csv(data_path / "monthly_stats.csv")
    yearly_stats.to_csv(data_path / "yearly_stats.csv")
    season_stats.to_csv(data_path / "season_stats.csv")
    plot_daily_temperature(df_clean, plots_path)
    plot_monthly_rainfall(monthly_stats, plots_path)
    plot_humidity_vs_temperature(df_clean, plots_path)
    plot_combined_figure(df_clean, monthly_stats, plots_path)

if __name__ == "__main__":
    main()
