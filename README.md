# Global Air Quality Intelligence Dashboard

## Overview
The Global Air Quality Intelligence Dashboard is a Data Science and Environmental Analytics project developed using Python. The project focuses on cleaning, preprocessing, analyzing, and visualizing real-world air quality datasets collected from multiple countries and cities.

The system performs advanced exploratory data analysis (EDA), pollution trend analysis, anomaly detection, and statistical visualization to generate meaningful environmental insights.

This project demonstrates real-world data preprocessing techniques and visualization storytelling using environmental intelligence data.

---

# Objectives

- Clean and preprocess raw environmental datasets
- Handle missing values, duplicates, and outliers
- Analyze pollution trends across countries and cities
- Detect environmental anomalies
- Generate visual insights using charts and heatmaps
- Understand air quality distribution patterns
- Build a strong data analytics portfolio project

---

# Features

## Data Cleaning
- Missing value handling
- Duplicate removal
- Datetime conversion
- Text normalization
- Outlier handling using IQR method

## Exploratory Data Analysis
- Pollution trend analysis
- Country-wise pollution comparison
- City-wise pollution analysis
- Correlation analysis
- Statistical summaries

## Visualization
- Histograms
- Boxplots
- Heatmaps
- Line charts
- Bar graphs

## Machine Learning
- Anomaly detection using Isolation Forest

---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data cleaning and preprocessing |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning |
| VS Code | Development environment |

---

# Dataset Information

The dataset contains:
- Air quality measurements
- Pollution statistics
- Country information
- City information
- Environmental indicators
- Time-series data

Dataset Type:
- Real-world environmental dataset

---

# Project Workflow

## Step 1: Data Collection
Import environmental dataset using Pandas.

## Step 2: Data Cleaning
- Remove duplicates
- Handle missing values
- Standardize columns
- Convert date columns

## Step 3: Outlier Detection
Use IQR method to identify and handle abnormal pollution readings.

## Step 4: Data Visualization
Generate:
- Pollution trend graphs
- Country comparison charts
- Correlation heatmaps
- Distribution plots

## Step 5: Anomaly Detection
Detect unusual environmental conditions using Isolation Forest.

---

# Visualizations Included

- Pollution Distribution
- Country-wise Pollution Analysis
- City-wise Pollution Comparison
- Correlation Heatmap
- Pollution Timeline
- Outlier Visualization
- Anomaly Detection Charts

---

# Folder Structure

```bash
air-quality-analytics-dashboard/
│
├── dataset/
│   └── waqi-covid19-airqualitydata-2026Q2.csv
│
├── visualizations/
│   ├── anomaly_detection.png
│   ├── city_pollution_analysis.png
│   ├── correlation_heatmap.png
│   ├── count_boxplot.png
│   ├── count_histogram.png
│   ├── country_pollution_analysis.png
│   ├── max_boxplot.png
│   ├── max_histogram.png
│   ├── median_boxplot.png
│   ├── median_histogram.png
│   ├── min_boxplot.png
│   ├── min_histogram.png
│   ├── pairplot.png
│   ├── pollution_timeline.png
│   ├── scatter_plot.png
│   ├── specie_analysis.png
│   ├── variance_boxplot.png
│   ├── variance_histogram.png
│   └── wordcloud.png
│
├── cleaned_air_quality_dataset.csv
├── final_processed_air_quality_dataset.csv
├── thiranex_Activity_01.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/GoutamNandhen/air-quality-analytics-dashboard.git
```

## Navigate to Project Folder

```bash
cd air-quality-analytics-dashboard
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Project

```bash
python thiranex_Activity_01.py
```

---

# Sample Insights

- Most polluted countries
- Pollution trends over time
- Environmental anomalies
- Correlation between environmental factors
- High-risk pollution zones

---

# Future Enhancements

- Streamlit Dashboard
- Real-time AQI monitoring
- Predictive analytics
- Pollution forecasting
- Interactive maps
- Cloud deployment

---

# Learning Outcomes

Through this project, the following concepts were learned:

- Data preprocessing
- Exploratory Data Analysis
- Visualization techniques
- Statistical analysis
- Machine learning basics
- Environmental analytics
- Real-world dataset handling

---

# Conclusion

This project demonstrates how Data Science techniques can be applied to environmental datasets for meaningful analysis and visualization. The project provides practical experience in preprocessing, analytics, anomaly detection, and storytelling with data.

---

# Author

Goutam Nandhen
B.Tech CSE (Data Science)