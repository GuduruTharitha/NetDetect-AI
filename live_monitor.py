import subprocess
import sys
import time
import pandas as pd

from pathlib import Path
from datetime import datetime


# Project directory
ROOT = Path(__file__).resolve().parent


# Monitoring settings
TOTAL_ROUNDS = 3
INTERVAL = 10


# Dataset paths
diagnostics_file = (
    ROOT / "dataset/connectivity_diagnostics.csv"
)

session_file = (
    ROOT / "dataset/live_session_data.csv"
)


session_records = []


print("=" * 60)
print("NETDETECT AI - LIVE NETWORK MONITOR")
print("=" * 60)

print("\nTotal Monitoring Rounds:", TOTAL_ROUNDS)

print("Interval:", INTERVAL, "seconds")

print("\nPress Ctrl+C to stop monitoring.")


try:

    for round_number in range(
        1, TOTAL_ROUNDS + 1
    ):

        print("\n" + "=" * 60)

        print(
            f"MONITORING ROUND "
            f"{round_number}/{TOTAL_ROUNDS}"
        )

        print(
            "Time:",
            datetime.now().strftime("%H:%M:%S")
        )

        print("=" * 60)


        # Count previously collected records
        if diagnostics_file.exists():

            previous_count = len(
                pd.read_csv(diagnostics_file)
            )

        else:

            previous_count = 0


        # Run existing network monitoring program
        subprocess.run(

            [
                sys.executable,
                str(ROOT / "network_monitor.py")
            ],

            cwd=ROOT,

            check=True

        )


        # Read latest diagnostics
        df = pd.read_csv(diagnostics_file)


        # Confirm new measurements were saved
        if len(df) <= previous_count:

            print("No new measurements found.")

            continue


        latest = df.iloc[-1].to_dict()

        latest["monitoring_round"] = round_number


        # Store monitoring results
        session_records.append(latest)


        # Save current session
        pd.DataFrame(
            session_records
        ).to_csv(
            session_file,
            index=False
        )


        print("\nRound completed successfully!")


        # Wait before next round
        if round_number < TOTAL_ROUNDS:

            print(
                f"\nWaiting {INTERVAL} seconds..."
            )

            time.sleep(INTERVAL)


except KeyboardInterrupt:

    print("\nMonitoring stopped by user.")


# Display session summary
if session_records:

    session_df = pd.DataFrame(
        session_records
    )


    print("\n" + "=" * 60)
    print("LIVE MONITORING SESSION SUMMARY")
    print("=" * 60)


    columns = [

        "monitoring_round",

        "timestamp",

        "icmp_success_percent",

        "dns_success_percent",

        "tcp_success_percent",

        "diagnosis"

    ]


    print(
        session_df[columns].to_string(
            index=False
        )
    )


    print("\nTotal Rounds Completed:",
          len(session_df))


    print("\nAverage ICMP Success:",
          session_df[
              "icmp_success_percent"
          ].mean(), "%")


    print("Average DNS Success:",
          session_df[
              "dns_success_percent"
          ].mean(), "%")


    print("Average TCP Success:",
          session_df[
              "tcp_success_percent"
          ].mean(), "%")


    print("\nSession data saved to:", session_file)


else:

    print("\nNo monitoring records collected.")


print("\nLive Monitoring Completed!")