import pandas as pd

data = {
    "latency_ms": [20, 250, 90, 30, 180],
    "packet_loss_percent": [0, 1, 25, 0, 5],
    "jitter_ms": [3, 20, 45, 4, 70],
    "dns_response_ms": [15, 30, 40, None, 80],
    "dns_success_percent": [100, 100, 80, 0, 95],
    "download_mbps": [100, 80, 35, 90, 8],
    "upload_mbps": [40, 30, 15, 35, 3],
    "network_status": [
        "Normal Network",
        "High Latency",
        "Packet Loss",
        "DNS Failure",
        "Network Congestion"
    ]
}

df = pd.DataFrame(data)

print("NETDETECT AI - SAMPLE DATASET")
print("=" * 70)

print(df.to_string(index=False))

print("\nDataset Shape:", df.shape)

print("\nInput Features:")
print(df.columns[:-1].tolist())

print("\nTarget Classes:")
print(df["network_status"].tolist())

df.to_csv("sample_network_data.csv", index=False)

print("\nDataset saved successfully!")