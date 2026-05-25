import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create results folder
os.makedirs("results", exist_ok=True)

# Load dataset
data = pd.read_csv("dataset/data.csv")

# Display dataset
print("\nFirst 5 Rows:")
print(data.head())

# Dataset information
print("\nDataset Information:")
print(data.info())

# Missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Statistical summary
print("\nStatistical Summary:")
print(data.describe())

# Remove duplicates
data = data.drop_duplicates()

# -----------------------------------
# Visualization 1: Sales Distribution
# -----------------------------------
plt.figure(figsize=(8,5))

sns.histplot(data.iloc[:, 0], bins=20)

plt.title("Data Distribution")

plt.savefig("results/data_distribution.png")

plt.close()

# -----------------------------------
# Visualization 2: Correlation Heatmap
# -----------------------------------
correlation = data.corr(numeric_only=True)

plt.figure(figsize=(10,6))

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Heatmap")

plt.savefig("results/correlation_heatmap.png")

plt.close()

print("\nProject Completed Successfully!")
print("Visualizations saved in results folder.")