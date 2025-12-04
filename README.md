# Weather Data Visualizer

This project is a Python-based Weather Data Visualizer. It loads real-world weather data from a CSV file, cleans and processes it, computes statistics and generates plots using Pandas, NumPy and Matplotlib.

## Features

- Load weather data from a CSV file
- Clean and preprocess data (datetime conversion, missing value handling)
- Compute daily, monthly and yearly statistics
- Group data by season for aggregate analysis
- Generate line, bar, scatter and combined plots
- Export cleaned data and statistics to CSV files
- Save all plots as PNG images
- Summary report in Markdown format

## Dataset

Place your raw weather CSV file at:

`data/weather_raw.csv`

The file should contain at least these columns:

- `date` (date of observation)
- `temperature`
- `rainfall`
- `humidity`

You can rename your dataset columns to match these names before running the script.

## Project Structure

```text
weather-data-visualizer-yourname/
    data/
        weather_raw.csv
        weather_cleaned.csv
        daily_stats.csv
        monthly_stats.csv
        yearly_stats.csv
        season_stats.csv
    plots/
        daily_temperature_trend.png
        monthly_rainfall_totals.png
        humidity_vs_temperature.png
        combined_temperature_rainfall.png
    weather_visualizer.py
    summary_report.md
    README.md
    requirements.txt
    .gitignore
# Python-assignment-4
