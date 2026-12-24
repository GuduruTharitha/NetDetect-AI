import subprocess
import socket
import time
import re
import pandas as pd
import numpy as np

from pathlib import Path
from datetime import datetime


def measure_network():

    response_times = []
    successful = 0
    total_packets = 10

    for i in range(total_packets):

        result = subprocess.run(
            ["ping", "-n", "1", "-w", "1000", "1.1.1.1"],
            capture_output=True,
            text=True,
            errors="replace"
        )

        match = re.search(
            r"time\s*([=<])\s*(\d+)\s*ms",
            result.stdout,
            re.IGNORECASE
        )

        if match:

            response_time = float(match.group(2))

            if match.group(1) == "<":
                response_time /= 2

            response_times.append(response_time)
            successful += 1

        else:
            response_times.append(np.nan)

    packet_loss = (
        (total_packets - successful) / total_packets
    ) * 100

    valid_times = [
        x for x in response_times
        if not np.isnan(x)
    ]

    latency = (
        np.mean(valid_times)
        if valid_times else np.nan
    )

    differences = [
        abs(b - a)
        for a, b in zip(
            response_times,
            response_times[1:]
        )
        if not np.isnan(a) and not np.isnan(b)
    ]

    jitter = (
        np.mean(differences)
        if differences else np.nan
    )

    return latency, packet_loss, jitter


# DNS measurement
def measure_dns():

    domains = [
        "example.com",
        "example.org",
        "example.net",
        "python.org",
        "github.com"
    ]

    response_times = []
    successful = 0

    for domain in domains * 2:

        start = time.perf_counter()

        try:

            socket.getaddrinfo(domain, None)

            elapsed = (
                time.perf_counter() - start
            ) * 1000

            response_times.append(elapsed)
            successful += 1

        except OSError:
            pass

    dns_success = successful / 10 * 100

    dns_response = (
        np.mean(response_times)
        if response_times else np.nan
    )

    return dns_response, dns_success


# TCP connectivity measurement
def measure_tcp():

    successful = 0
    response_times = []
    attempts = 5

    for i in range(attempts):

        try:

            start = time.perf_counter()

            with socket.create_connection(
                ("google.com", 443),
                timeout=3
            ):

                elapsed = (
                    time.perf_counter() - start
                ) * 1000

                response_times.append(elapsed)
                successful += 1

        except OSError:
            pass

    tcp_success = successful / attempts * 100

    tcp_response = (
        np.mean(response_times)
        if response_times else np.nan
    )

    return tcp_response, tcp_success


# Connectivity diagnosis
def diagnose_network(loss, dns_success, tcp_success):

    if loss == 100 and tcp_success > 0:

        return (
            "Possible ICMP filtering - "
            "TCP connectivity available"
        )

    elif dns_success == 0 and tcp_success == 0:

        return (
            "DNS lookup or broader "
            "connectivity problem suspected"
        )

    elif tcp_success == 0:

        return "TCP connectivity problem suspected"

    elif loss > 0:

        return "Partial ICMP packet loss detected"

    elif dns_success < 100 or tcp_success < 100:

        return "Intermittent connectivity detected"

    else:

        return "Basic connectivity tests successful"


# Display missing values clearly
def format_value(value, unit):

    if pd.isna(value):
        return "N/A"

    return f"{value:.2f} {unit}"


# Save records without overwriting old data
def save_record(record, file_path):

    df = pd.DataFrame([record])

    df.to_csv(
        file_path,
        mode="a",
        header=not file_path.exists(),
        index=False
    )


# Main program
print("=" * 60)
print("NETDETECT AI - INTELLIGENT NETWORK MONITOR")
print("=" * 60)

print("\nPerforming ICMP test...")

latency, packet_loss, jitter = measure_network()

print("Performing DNS test...")

dns_response, dns_success = measure_dns()

print("Performing TCP connectivity test...")

tcp_response, tcp_success = measure_tcp()


diagnosis = diagnose_network(
    packet_loss,
    dns_success,
    tcp_success
)

timestamp = datetime.now().isoformat(
    timespec="seconds"
)


# Original network measurement format
network_data = {
    "timestamp": timestamp,
    "latency_ms": round(latency, 2),
    "packet_loss_percent": round(packet_loss, 2),
    "jitter_ms": round(jitter, 2),
    "dns_response_ms": round(dns_response, 2),
    "dns_success_percent": round(dns_success, 2),
    "download_mbps": np.nan,
    "upload_mbps": np.nan,
    "network_status": "Unlabelled"
}


# Additional connectivity diagnostics
diagnostic_data = {
    "timestamp": timestamp,

    "icmp_success_percent": 100 - packet_loss,

    "dns_success_percent": dns_success,

    "tcp_connect_time_ms": round(tcp_response, 2),

    "tcp_success_percent": tcp_success,

    "diagnosis": diagnosis
}


# Save both datasets
Path("dataset").mkdir(exist_ok=True)

save_record(
    network_data,
    Path("dataset/real_network_data.csv")
)

save_record(
    diagnostic_data,
    Path("dataset/connectivity_diagnostics.csv")
)


# Display final results
print("\n" + "=" * 60)
print("NETWORK ANALYSIS RESULTS")
print("=" * 60)

print("Latency:", format_value(latency, "ms"))

print(f"ICMP Packet Loss: {packet_loss:.2f}%")

print("Jitter:", format_value(jitter, "ms"))

print(
    "DNS Response Time:",
    format_value(dns_response, "ms")
)

print(f"DNS Success Rate: {dns_success:.2f}%")

print(
    "TCP Connection Time:",
    format_value(tcp_response, "ms")
)

print(f"TCP Success Rate: {tcp_success:.2f}%")

print("\nNETWORK DIAGNOSIS:")
print(diagnosis)

print("\nAll network measurements saved successfully!")
print("=" * 60)