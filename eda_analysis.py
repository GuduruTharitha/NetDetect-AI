import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path


# Load training dataset
df = pd.read_csv(
    "dataset/processed/train_data.csv"
)


# Create visualizations folder
folder = Path("visualizations")
folder.mkdir(exist_ok=True)


# Set graph style
sns.set_theme(style="whitegrid")


# Define class order
classes = [
    "Normal Network",
    "High Latency",
    "Packet Loss",
    "DNS Failure",
    "Network Congestion"
]


print("=" * 60)
print("NETDETECT AI - EXPLORATORY DATA ANALYSIS")
print("=" * 60)

print("\nDataset Shape:", df.shape)

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())


# Graph 1: Class Distribution
plt.figure(figsize=(10, 6))

sns.countplot(
    data=df,
    x="network_status",
    order=classes,
    color="steelblue"
)

plt.title("Network Status Class Distribution")
plt.xlabel("Network Status")
plt.ylabel("Number of Records")
plt.xticks(rotation=25)
plt.tight_layout()

plt.savefig(
    folder / "class_distribution.png",
    dpi=200
)

plt.close()

print("\n1. Class Distribution saved")


# Graph 2: Correlation Heatmap
plt.figure(figsize=(12, 8))

numeric_data = df.select_dtypes(
    include="number"
)

correlation = numeric_data.corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    vmin=-1,
    vmax=1,
    square=True
)

plt.title("Network Features Correlation Heatmap")
plt.tight_layout()

plt.savefig(
    folder / "correlation_heatmap.png",
    dpi=200
)

plt.close()

print("2. Correlation Heatmap saved")


# Graph 3: Latency Analysis
plt.figure(figsize=(11, 6))

sns.boxplot(
    data=df,
    x="network_status",
    y="latency_ms",
    order=classes,
    color="skyblue"
)

plt.title("Latency Analysis by Network Status")
plt.xlabel("Network Status")
plt.ylabel("Latency (ms)")
plt.xticks(rotation=25)
plt.tight_layout()

plt.savefig(
    folder / "latency_analysis.png",
    dpi=200
)

plt.close()

print("3. Latency Analysis saved")


# Graph 4: Network Fault Distribution
plt.figure(figsize=(11, 7))

sns.scatterplot(
    data=df,
    x="latency_ms",
    y="packet_loss_percent",
    hue="network_status",
    hue_order=classes,
    palette="Set1",
    alpha=0.7
)

plt.title("Latency vs Packet Loss")
plt.xlabel("Latency (ms)")
plt.ylabel("Packet Loss (%)")
plt.tight_layout()

plt.savefig(
    folder / "network_fault_distribution.png",
    dpi=200
)

plt.close()

print("4. Network Fault Distribution saved")


# Graph 5: Feature Distribution
numeric_data.hist(
    figsize=(15, 12),
    bins=25,
    color="steelblue",
    edgecolor="black"
)

plt.suptitle(
    "Network Feature Distributions",
    fontsize=18
)

plt.tight_layout(
    rect=[0, 0, 1, 0.96]
)

plt.savefig(
    folder / "feature_distribution.png",
    dpi=200
)

plt.close()

print("5. Feature Distribution saved")


print("\n" + "=" * 60)
print("All visualizations generated successfully!")
print("Graphs saved in: visualizations/")
print("=" * 60)