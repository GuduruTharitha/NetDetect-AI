import pandas as pd
import numpy as np
import joblib

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

from sklearn.model_selection import (
    StratifiedKFold,
    cross_validate
)


# Load training dataset
df = pd.read_csv(
    "dataset/processed/train_data.csv"
)


# Separate features and target
X = df.drop(columns=["network_status"])
y = df["network_status"]


print("=" * 60)
print("NETDETECT AI - MODEL COMPARISON")
print("=" * 60)


# Define machine learning algorithms
algorithms = {

    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        n_jobs=-1
    ),

    "Decision Tree": DecisionTreeClassifier(
        random_state=42
    ),

    "SVM": SVC(
        kernel="rbf",
        probability=True,
        random_state=42
    ),

    "Logistic Regression": LogisticRegression(
        max_iter=3000,
        random_state=42
    )

}


# Cross-validation setup
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)


results = []
pipelines = {}


# Evaluate each algorithm
for name, classifier in algorithms.items():

    print(f"\nEvaluating {name}...")


    steps = [

        (
            "imputer",
            SimpleImputer(
                strategy="median",
                add_indicator=True
            )
        )

    ]


    # Scale features for SVM and Logistic Regression
    if name in ["SVM", "Logistic Regression"]:

        steps.append(
            ("scaler", StandardScaler())
        )


    steps.append(
        ("classifier", classifier)
    )


    model = Pipeline(steps)


    scores = cross_validate(
        model,
        X,
        y,
        cv=cv,
        scoring=[
            "accuracy",
            "precision_macro",
            "recall_macro",
            "f1_macro"
        ]
    )


    accuracy = np.mean(
        scores["test_accuracy"]
    )

    precision = np.mean(
        scores["test_precision_macro"]
    )

    recall = np.mean(
        scores["test_recall_macro"]
    )

    f1 = np.mean(
        scores["test_f1_macro"]
    )


    results.append({

        "Model": name,

        "Accuracy": accuracy,

        "Precision": precision,

        "Recall": recall,

        "F1 Score": f1

    })


    pipelines[name] = model


    print(f"Accuracy: {accuracy * 100:.2f}%")

    print(f"Precision: {precision:.4f}")

    print(f"Recall: {recall:.4f}")

    print(f"F1 Score: {f1:.4f}")


# Create model comparison table
results_df = pd.DataFrame(results)


# Select best model using macro F1 score
results_df = results_df.sort_values(

    by=["F1 Score", "Accuracy"],

    ascending=False

).reset_index(drop=True)


print("\n" + "=" * 60)
print("FINAL MODEL COMPARISON")
print("=" * 60)

print(results_df.to_string(index=False))


# Create folders
Path("models").mkdir(exist_ok=True)

Path("visualizations").mkdir(exist_ok=True)


# Save comparison results
results_df.to_csv(

    "models/model_comparison.csv",

    index=False

)


# Select best performing model
best_name = results_df.iloc[0]["Model"]

best_model = pipelines[best_name]


print("\nBest Performing Model:", best_name)


# Train selected model
best_model.fit(X, y)


# Save best model
joblib.dump(

    best_model,

    "models/best_model.joblib"

)


# Create comparison graph
plt.figure(figsize=(10, 6))


bars = plt.bar(

    results_df["Model"],

    results_df["Accuracy"] * 100,

    color=[
        "#22C55E",
        "#3B82F6",
        "#F59E0B",
        "#8B5CF6"
    ]

)


# Display accuracy above each bar
for bar in bars:

    height = bar.get_height()

    plt.text(

        bar.get_x() + bar.get_width() / 2,

        height + 0.5,

        f"{height:.2f}%",

        ha="center"

    )


plt.title("Machine Learning Model Comparison")

plt.xlabel("Algorithm")

plt.ylabel("Cross-Validation Accuracy (%)")

plt.ylim(0, 110)

plt.xticks(rotation=15)

plt.tight_layout()


plt.savefig(

    "visualizations/model_comparison.png",

    dpi=200

)

plt.close()


print("\nBest model saved successfully!")

print("Comparison results saved!")

print("Comparison graph generated!")

print("\nModel comparison completed successfully!")