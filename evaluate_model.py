import pandas as pd
import joblib

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


# Load testing dataset
df = pd.read_csv(
    "dataset/processed/test_data.csv"
)


# Load best trained model
model = joblib.load(
    "models/best_model.joblib"
)


# Load model comparison results
comparison = pd.read_csv(
    "models/model_comparison.csv"
)

best_name = comparison.iloc[0]["Model"]


# Separate test features and target
X_test = df[model.feature_names_in_]

y_test = df["network_status"]


print("=" * 60)
print("NETDETECT AI - FINAL MODEL EVALUATION")
print("=" * 60)


print("\nSelected Model:", best_name)

print("Testing Dataset Shape:", X_test.shape)


# Predict network status
y_pred = model.predict(X_test)


# Calculate metrics
accuracy = accuracy_score(
    y_test,
    y_pred
)

precision = precision_score(
    y_test,
    y_pred,
    average="macro",
    zero_division=0
)

recall = recall_score(
    y_test,
    y_pred,
    average="macro",
    zero_division=0
)

f1 = f1_score(
    y_test,
    y_pred,
    average="macro",
    zero_division=0
)


# Display evaluation results
print("\nMODEL PERFORMANCE")

print(f"Accuracy: {accuracy * 100:.2f}%")

print(f"Precision: {precision:.4f}")

print(f"Recall: {recall:.4f}")

print(f"F1 Score: {f1:.4f}")


# Calculate correct and incorrect predictions
correct = (y_test == y_pred).sum()

incorrect = len(y_test) - correct


print("\nTotal Predictions:", len(y_test))

print("Correct Predictions:", correct)

print("Incorrect Predictions:", incorrect)


# Classification report
report = classification_report(
    y_test,
    y_pred,
    zero_division=0
)

print("\nCLASSIFICATION REPORT")

print(report)


# Generate confusion matrix
labels = model.classes_

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=labels
)


print("\nCONFUSION MATRIX")
print(cm)


# Create output folders
Path("visualizations").mkdir(exist_ok=True)

Path("models").mkdir(exist_ok=True)


# Plot confusion matrix
plt.figure(figsize=(10, 8))

sns.heatmap(

    cm,

    annot=True,

    fmt="d",

    cmap="Blues",

    xticklabels=labels,

    yticklabels=labels

)

plt.title(
    f"Confusion Matrix - {best_name}"
)

plt.xlabel("Predicted Network Status")

plt.ylabel("Actual Network Status")

plt.xticks(rotation=30)

plt.yticks(rotation=0)

plt.tight_layout()


plt.savefig(

    "visualizations/confusion_matrix.png",

    dpi=200

)

plt.close()


# Save evaluation metrics
metrics = pd.DataFrame([{

    "Model": best_name,

    "Accuracy": accuracy,

    "Precision": precision,

    "Recall": recall,

    "F1 Score": f1,

    "Correct Predictions": correct,

    "Incorrect Predictions": incorrect

}])


metrics.to_csv(

    "models/evaluation_results.csv",

    index=False

)


# Save classification report
Path(
    "models/classification_report.txt"
).write_text(
    report,
    encoding="utf-8"
)


# Save actual and predicted results
prediction_results = X_test.copy()

prediction_results["Actual Status"] = y_test

prediction_results["Predicted Status"] = y_pred


prediction_results.to_csv(

    "models/test_predictions.csv",

    index=False

)


print("\n" + "=" * 60)

print("Confusion Matrix saved!")

print("Evaluation Results saved!")

print("Classification Report saved!")

print("Test Predictions saved!")

print("\nModel evaluation completed successfully!")

print("=" * 60)