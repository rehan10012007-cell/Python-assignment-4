# Weather Data Analysis Report

## 1. Introduction

This report presents an analysis of local weather data using Python. The goal is to understand temperature, rainfall and humidity patterns over time and highlight any notable trends or anomalies.

## 2. Dataset Description

The dataset contains daily weather observations with the following main columns:

- Date
- Temperature
- Rainfall
- Humidity

The data was cleaned by converting the date column to a proper datetime format, sorting by date and removing rows with missing or invalid numerical values.

## 3. Data Cleaning

The raw CSV file was loaded into a Pandas DataFrame. The date column was parsed as datetime and set as the index. Rows with invalid dates or missing values in temperature, rainfall or humidity were removed. The cleaned dataset was then saved as a new CSV file.

## 4. Statistical Analysis

Daily, monthly and yearly statistics were calculated for temperature, rainfall and humidity.

- Daily statistics include mean, minimum, maximum and standard deviation of temperature, along with daily rainfall totals and average humidity.
- Monthly statistics show the average and spread of temperature, monthly rainfall totals and mean humidity.
- Yearly statistics summarise longer-term trends.

Seasons (Winter, Summer, Monsoon and Post-monsoon) were defined based on month, and seasonal aggregates were computed for temperature, rainfall and humidity.

## 5. Visualizations

Several plots were generated to better understand the weather patterns:

1. Daily Temperature Trend Line Chart  
   This plot shows how temperature changes over time from day to day. It helps reveal warming or cooling periods, as well as any sudden spikes.

2. Monthly Rainfall Bar Chart  
   This chart displays total rainfall for each month. It highlights the wettest and driest months and shows the concentration of rainfall during monsoon periods.

3. Humidity vs Temperature Scatter Plot  
   This plot visualises the relationship between temperature and humidity. It helps indicate whether higher temperatures are associated with higher or lower humidity levels.

4. Combined Temperature and Rainfall Figure  
   A combined figure places the daily temperature trend and monthly rainfall totals together using subplots. This makes it easier to compare temperature patterns with rainfall timing.

All plots were saved as PNG image files for reference.

## 6. Grouping and Aggregation

The data was grouped by month and by season. Monthly groups were used to calculate average temperature, total rainfall and mean humidity per month. Seasonal groups showed how weather conditions differ between Winter, Summer, Monsoon and Post-monsoon periods.

These groupings indicate which seasons have the highest temperatures, heaviest rainfall and most humid conditions.

## 7. Insights and Observations

Key observations from the analysis include:

- Identification of the hottest and coolest months.
- Detection of the rainiest months and overall monsoon pattern.
- General relationship between humidity and temperature across the dataset.
- Seasonal differences in temperature, rainfall and humidity.

Exact numerical values and extremes depend on the specific dataset used.

## 8. Conclusion

The project demonstrates how Python, Pandas, NumPy and Matplotlib can be used together to clean real-world weather data, compute useful statistics and create clear visualizations. The results help build climate awareness and can support sustainability discussions by revealing local weather patterns and trends.
