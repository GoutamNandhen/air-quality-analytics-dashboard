import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import LabelEncoder
from wordcloud import WordCloud

# LOAD DATASET

file_path = r"F:\projects\thiranex\air-quality-analytics-dashboard\waqi-covid19-airqualitydata-2026Q2.csv"
df = pd.read_csv(
    file_path,
    skiprows=4
)

# BASIC INFORMATION

print("\nFIRST 5 ROWS")
print(df.head())

print("\nDATASET INFO")
print(df.info())

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns)

print("\nMISSING VALUES")
print(df.isnull().sum())

# DATA CLEANING

df.drop_duplicates(inplace=True)

df.columns = df.columns.str.strip().str.lower()

for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = df[col].astype(str).str.strip().str.lower()


# DATE CONVERSION
 

if 'date' in df.columns:
    df['date'] = pd.to_datetime(df['date'], errors='coerce')


# NUMERIC COLUMNS


numeric_cols = df.select_dtypes(include=np.number).columns

print("\nNUMERIC COLUMNS")
print(numeric_cols)


# HANDLE MISSING VALUES


for col in numeric_cols:
    df[col].fillna(df[col].median(), inplace=True)


# OUTLIER HANDLING USING IQR


for col in numeric_cols:

    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)

    iqr = q3 - q1

    lower = q1 - (1.5 * iqr)
    upper = q3 + (1.5 * iqr)

    df[col] = np.where(df[col] < lower, lower, df[col])
    df[col] = np.where(df[col] > upper, upper, df[col])

print("\nOUTLIERS HANDLED SUCCESSFULLY")


# SAVE CLEANED DATASET


df.to_csv("cleaned_air_quality_dataset.csv", index=False)


# VISUALIZATION 1 - HISTOGRAMS


for col in numeric_cols:

    plt.figure(figsize=(10, 5))

    sns.histplot(df[col], kde=True)

    plt.title(f"Distribution of {col}")

    plt.xlabel(col)

    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig(f"{col}_histogram.png")

    plt.show()


# VISUALIZATION 2 - BOXPLOTS


for col in numeric_cols:

    plt.figure(figsize=(10, 5))

    sns.boxplot(x=df[col])

    plt.title(f"Boxplot of {col}")

    plt.tight_layout()

    plt.savefig(f"{col}_boxplot.png")

    plt.show()


# VISUALIZATION 3 - CORRELATION HEATMAP


if len(numeric_cols) > 1:

    plt.figure(figsize=(12, 8))

    sns.heatmap(
        df[numeric_cols].corr(),
        annot=True,
        cmap='coolwarm',
        linewidths=0.5
    )

    plt.title("Correlation Heatmap")

    plt.tight_layout()

    plt.savefig("correlation_heatmap.png")

    plt.show()


# VISUALIZATION 4 - COUNTRY ANALYSIS


if 'country' in df.columns:

    country_avg = (
        df.groupby('country')['median']
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(12, 6))

    country_avg.plot(kind='bar')

    plt.title("Top 10 Countries by Pollution")

    plt.xlabel("Country")

    plt.ylabel("Average Pollution")

    plt.tight_layout()

    plt.savefig("country_pollution_analysis.png")

    plt.show()


# VISUALIZATION 5 - CITY ANALYSIS


if 'city' in df.columns:

    city_avg = (
        df.groupby('city')['median']
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(12, 6))

    city_avg.plot(kind='bar')

    plt.title("Top 10 Polluted Cities")

    plt.xlabel("City")

    plt.ylabel("Average Pollution")

    plt.tight_layout()

    plt.savefig("city_pollution_analysis.png")

    plt.show()


# VISUALIZATION 6 - SPECIE ANALYSIS


if 'specie' in df.columns:

    specie_avg = (
        df.groupby('specie')['median']
        .mean()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(12, 6))

    specie_avg.plot(kind='bar')

    plt.title("Average Pollution by Specie")

    plt.xlabel("Specie")

    plt.ylabel("Average Value")

    plt.tight_layout()

    plt.savefig("specie_analysis.png")

    plt.show()


# VISUALIZATION 7 - TIME SERIES ANALYSIS


if 'date' in df.columns:

    timeline = (
        df.groupby(df['date'].dt.date)['median']
        .mean()
    )

    plt.figure(figsize=(14, 6))

    timeline.plot()

    plt.title("Pollution Trend Over Time")

    plt.xlabel("Date")

    plt.ylabel("Average Pollution")

    plt.tight_layout()

    plt.savefig("pollution_timeline.png")

    plt.show()


# VISUALIZATION 8 - PAIRPLOT


if len(numeric_cols) > 1:

    sns.pairplot(df[numeric_cols])

    plt.savefig("pairplot.png")

    plt.show()


# VISUALIZATION 9 - ANOMALY DETECTION


if len(numeric_cols) > 0:

    iso = IsolationForest(
        contamination=0.02,
        random_state=42
    )

    df['anomaly'] = iso.fit_predict(df[numeric_cols])

    plt.figure(figsize=(8, 5))

    sns.countplot(x=df['anomaly'])

    plt.title("Anomaly Detection")

    plt.xlabel("Anomaly")

    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig("anomaly_detection.png")

    plt.show()


# VISUALIZATION 10 - SCATTER PLOT


if len(numeric_cols) >= 2:

    plt.figure(figsize=(10, 6))

    sns.scatterplot(
        x=df[numeric_cols[0]],
        y=df[numeric_cols[1]]
    )

    plt.title(f"{numeric_cols[0]} vs {numeric_cols[1]}")

    plt.tight_layout()

    plt.savefig("scatter_plot.png")

    plt.show()


# VISUALIZATION 11 - WORD CLOUD


text_cols = df.select_dtypes(include=['object']).columns

combined_text = ""

for col in text_cols:

    combined_text += " ".join(
        df[col].fillna("").astype(str)
    )

wordcloud = WordCloud(
    width=1200,
    height=600,
    background_color='white'
).generate(combined_text)

plt.figure(figsize=(15, 7))

plt.imshow(wordcloud, interpolation='bilinear')

plt.axis('off')

plt.title("Word Cloud")

plt.tight_layout()

plt.savefig("wordcloud.png")

plt.show()


# LABEL ENCODING


categorical_cols = df.select_dtypes(include=['object']).columns

encoder = LabelEncoder()

for col in categorical_cols:

    try:
        df[col] = encoder.fit_transform(df[col])
    except:
        pass


# FINAL STATISTICAL SUMMARY


print("\nSTATISTICAL SUMMARY")

print(df.describe())


# SAVE FINAL DATASET


df.to_csv("final_processed_air_quality_dataset.csv", index=False)

print("\nPROJECT COMPLETED SUCCESSFULLY")

print("\nALL VISUALIZATIONS SAVED")