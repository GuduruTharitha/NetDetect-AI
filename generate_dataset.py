import pandas as pd
import numpy as np
from pathlib import Path

rng = np.random.default_rng(42)

records = []

# Number of records for each class
RECORDS_PER_CLASS = 300

# Simulated network conditions
conditions = {
    "Normal Network": {
        "latency": (5, 70),
        "loss": (0, 3),
        "jitter": (1, 15),
        "dns_time": (5, 90),
        "dns_success": (90, 100),
        "download": (30, 150),
        "upload": (10, 80)
    },

    "High Latency": {
        "latency": (100, 500),
        "loss": (0, 8),
        "jitter": (5, 60),
        "dns_time": (20, 200),
        "dns_success": (80, 100),
        "download": (15, 120),
        "upload": (5, 60)
    },

    "Packet Loss": {
        "latency": (30, 250),
        "loss": (8, 45),
        "jitter": (10, 100),
        "dns_time": (20, 250),
        "dns_success": (50, 100),
        "download": (5, 70),
        "upload": (2, 35)
    },

    "DNS Failure": {
        "latency": (5, 150),
        "loss": (0, 10),
        "jitter": (1, 40),
        "dns_time": (100, 1500),
        "dns_success": (0, 50),
        "download": (20, 150),
        "upload": (5, 80)
    },

    "Network Congestion": {
        "latency": (70, 400),
        "loss": (1, 15),
        "jitter": (20, 120),
        "dns_time": (20, 350),
        "dns_success": (70, 100),
        "download": (1, 35),
        "upload": (0.5, 15)
    }
}


# Generate network records
for status, values in conditions.items():

    for i in range(RECORDS_PER_CLASS):

        dns_success = int(
            rng.integers(
                values["dns_success"][0] // 10,
                values["dns_success"][1] // 10 + 1
            )
        ) * 10

        dns_response = (
            np.nan if dns_success == 0
            else round(rng.uniform(*values["dns_time"]), 2)
        )

        record = {
            "latency_ms": round(
                rng.uniform(*values["latency"]), 2
            ),

            "packet_loss_percent": round(
                rng.uniform(*values["loss"]), 2
            ),

            "jitter_ms": round(
                rng.uniform(*values["jitter"]), 2
            ),

            "dns_response_ms": dns_response,

            "dns_success_percent": dns_success,

            "download_mbps": round(
                rng.uniform(*values["download"]), 2
            ),

            "upload_mbps": round(
                rng.uniform(*values["upload"]), 2
            ),

            "network_status": status
        }

        records.append(record)


# Create DataFrame
df = pd.DataFrame(records)

# Shuffle the records
df = df.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)


# Create dataset folder
dataset_folder = Path("dataset")
dataset_folder.mkdir(exist_ok=True)

# Save dataset
file_path = dataset_folder / "network_data.csv"

df.to_csv(file_path, index=False)


# Display dataset information
print("=" * 60)
print("NETDETECT AI - DATASET GENERATION")
print("=" * 60)

print("\nFirst 5 Records:")
print(df.head().to_string(index=False))

print("\nDataset Shape:", df.shape)

print("\nClass Distribution:")
print(df["network_status"].value_counts())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

print("\nDataset saved to:", file_path)

print("\nDataset generated successfully!")