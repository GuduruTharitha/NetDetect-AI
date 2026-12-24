import pandas as pd
import numpy as np
import joblib

from pathlib import Path

from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

from sklearn.model_selection import (
    StratifiedKFold,
    cross_validate
)


# Load training dataset
df = pd.read_csv(
    "dataset/processed/train_data.csv"
)


print("=" * 60)
print("NETDETECT AI - MODEL TRAINING")
print("=" * 60)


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


# Separate features and target
X_train = df[features]
y_train = df[target]


print("\nTraining Features:", X_train.shape)
print("Training Labels:", y_train.shape)


# Create machine learning pipeline
model = Pipeline([

    (
        "imputer",
        SimpleImputer(
            strategy="median",
            add_indicator=True
        )
    ),

    (
        "classifier",
        RandomForestClassifier(
            n_estimators=200,
            random_state=42,
            n_jobs=-1
        )
    )

])


# Cross-validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)


print("\nPerforming 5-Fold Cross-Validation...")


scores = cross_validate(
    model,
    X_train,
    y_train,
    cv=cv,
    scoring=[
        "accuracy",
        "f1_macro"
    ]
)


# Display cross-validation results
print("\nCross-Validation Accuracy:")


for i, score in enumerate(
    scores["test_accuracy"],
    start=1
):

    print(
        f"Fold {i}: {score * 100:.2f}%"
    )


mean_accuracy = np.mean(
    scores["test_accuracy"]
)


mean_f1 = np.mean(
    scores["test_f1_macro"]
)


print(
    f"\nMean CV Accuracy: "
    f"{mean_accuracy * 100:.2f}%"
)

print(
    f"Mean Macro F1 Score: "
    f"{mean_f1:.4f}"
)


# Train final baseline model
print("\nTraining Random Forest Model...")

model.fit(
    X_train,
    y_train
)


# Create models folder
folder = Path("models")
folder.mkdir(exist_ok=True)


# Save trained model
model_path = folder / "random_forest.joblib"

joblib.dump(
    model,
    model_path
)


# Display model information
print("\n" + "=" * 60)
print("MODEL TRAINING RESULTS")
print("=" * 60)

print("Algorithm: Random Forest")

print("Number of Trees: 200")

print("Number of Input Features: 7")

print("\nTarget Classes:")

print(model.classes_)

print("\nModel saved to:", model_path)

print("\nModel trained successfully!")

print("=" * 60)