import pandas as pd
import numpy as np
import joblib

from pathlib import Path


ROOT = Path(__file__).resolve().parent


# Input features
FEATURES = [
    "latency_ms",
    "packet_loss_percent",
    "jitter_ms",
    "dns_response_ms",
    "dns_success_percent",
    "download_mbps",
    "upload_mbps"
]


# Load trained model
def load_model():

    return joblib.load(
        ROOT / "models/best_model.joblib"
    )


# Predict network condition
def predict_fault(data):

    input_df = pd.DataFrame(
        [data],
        columns=FEATURES
    )

    input_df = input_df.apply(
        pd.to_numeric,
        errors="coerce"
    )

    row = input_df.iloc[0]


    # Validate input measurements
    required = FEATURES.copy()

    if row["dns_success_percent"] == 0:

        required.remove("dns_response_ms")


    missing = [
        feature for feature in required
        if pd.isna(row[feature])
    ]


    if missing:

        raise ValueError(
            "Insufficient measurements: "
            + ", ".join(missing)
        )


    for feature in FEATURES:

        value = row[feature]

        if pd.notna(value):

            if not np.isfinite(value) or value < 0:

                raise ValueError(
                    f"Invalid value for {feature}"
                )


    for feature in [
        "packet_loss_percent",
        "dns_success_percent"
    ]:

        if row[feature] > 100:

            raise ValueError(
                f"{feature} must be between 0 and 100."
            )


    # Avoid misleading predictions if all pings fail
    if row["packet_loss_percent"] == 100:

        raise ValueError(
            "ICMP replies unavailable. "
            "Use connectivity diagnostics instead."
        )


    # Load model
    model = load_model()


    # Make prediction
    prediction = model.predict(input_df)[0]


    # Model probability estimates
    probabilities = model.predict_proba(
        input_df
    )[0]


    probability_table = pd.DataFrame({

        "Network Status": model.classes_,

        "Model Score (%)": probabilities * 100

    })


    probability_table = probability_table.sort_values(

        by="Model Score (%)",

        ascending=False

    )


    return prediction, probability_table


# Get latest network measurements
def get_live_data():

    df = pd.read_csv(

        ROOT / "dataset/real_network_data.csv"

    )

    latest = df.iloc[-1]

    data = latest[FEATURES].to_dict()


    print("\nLatest measurement timestamp:")

    print(latest["timestamp"])


    # Ask for measured speeds, not invented values
    for feature, label in [

        ("download_mbps", "Download speed"),

        ("upload_mbps", "Upload speed")

    ]:

        if pd.isna(data[feature]):

            value = input(

                f"Enter measured {label} "
                "(Mbps), or press Enter to skip: "

            ).strip()


            data[feature] = (
                float(value) if value else np.nan
            )


    return data


# Main program
if __name__ == "__main__":

    print("=" * 60)

    print("NETDETECT AI - FAULT PREDICTION")

    print("=" * 60)


    print("\n1. Test with sample network measurements")

    print("2. Analyze latest real network measurements")


    choice = input("\nEnter your choice: ")


    try:

        if choice == "1":

            # Synthetic sample for testing
            data = {

                "latency_ms": 20,

                "packet_loss_percent": 0,

                "jitter_ms": 3,

                "dns_response_ms": 15,

                "dns_success_percent": 100,

                "download_mbps": 100,

                "upload_mbps": 40

            }


        elif choice == "2":

            data = get_live_data()


        else:

            raise ValueError("Invalid choice.")


        print("\nNETWORK MEASUREMENTS")

        for feature, value in data.items():

            print(f"{feature}: {value}")


        prediction, scores = predict_fault(data)


        print("\n" + "=" * 60)

        print("AI PREDICTION RESULT")

        print("=" * 60)


        print("\nPredicted Network Status:")

        print(prediction)


        print("\nModel Scores:")

        print(
            scores.to_string(
                index=False,
                float_format=lambda x: f"{x:.2f}"
            )
        )


        print(
            "\nNote: Model trained on synthetic data."
        )


        print("\nPrediction completed successfully!")


    except ValueError as error:

        print("\nPrediction unavailable:")

        print(error)