import pandas as pd
import numpy as np

from pathlib import Path
from sklearn.model_selection import train_test_split


# Load dataset
df = pd.read_csv("dataset/network_data.csv")

print("=" * 60)
print("NETDETECT AI - DATA PREPROCESSING")
print("=" * 60)

print("\nOriginal Dataset Shape:", df.shape)


# Input features
features = [
    "latency_ms",
    "packet_loss_percent",
    "jitter_ms",
    "dns_response_ms",
    "dns_success_percent",
    "download_mbps",
    "upload_mbps"
]

target = "network_status"


# Check missing values
print("\nMissing Values Before Preprocessing:")
print(df.isnull().sum())


# Convert features into numeric values
for column in features:

    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )


# Remove duplicate records
duplicates = df.duplicated().sum()

df = df.drop_duplicates().reset_index(drop=True)

print("\nDuplicate Records Removed:", duplicates)


# Validate numerical values
valid = pd.Series(True, index=df.index)

for column in features:

    valid = valid & (
        df[column].isna() |
        (
            np.isfinite(df[column]) &
            (df[column] >= 0)
        )
    )


# Validate percentage columns
for column in [
    "packet_loss_percent",
    "dns_success_percent"
]:

    valid = valid & (
        df[column].between(0, 100)
    )


# Remove invalid records
invalid_records = (~valid).sum()

df = df.loc[valid].reset_index(drop=True)

print("\nInvalid Records Removed:", invalid_records)


# Validate target classes
allowed_classes = [
    "Normal Network",
    "High Latency",
    "Packet Loss",
    "DNS Failure",
    "Network Congestion"
]

df = df[
    df[target].isin(allowed_classes)
].reset_index(drop=True)


# Check remaining missing values
print("\nRemaining Missing Values:")
print(df.isnull().sum())


# Separate input features and target
X = df[features]
y = df[target]

print("\nInput Features Shape:", X.shape)
print("Target Shape:", y.shape)


# Split into training and testing datasets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# Combine features and target
train_data = X_train.copy()
train_data[target] = y_train

test_data = X_test.copy()
test_data[target] = y_test


# Create processed dataset folder
folder = Path("dataset/processed")
folder.mkdir(parents=True, exist_ok=True)


# Save training data
train_data.to_csv(
    folder / "train_data.csv",
    index=False
)


# Save testing data
test_data.to_csv(
    folder / "test_data.csv",
    index=False
)


# Display final results
print("\n" + "=" * 60)
print("PREPROCESSING RESULTS")
print("=" * 60)

print("\nCleaned Dataset Shape:", df.shape)

print("Training Features Shape:", X_train.shape)
print("Testing Features Shape:", X_test.shape)

print("Training Target Shape:", y_train.shape)
print("Testing Target Shape:", y_test.shape)

print("\nTraining Class Distribution:")
print(y_train.value_counts())

print("\nTesting Class Distribution:")
print(y_test.value_counts())

print("\nTraining and testing datasets saved!")

print("Data preprocessing completed successfully!")