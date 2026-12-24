import streamlit as st
import pandas as pd
from datetime import datetime
from troubleshooting import get_troubleshooting


def show_diagnosis(prediction, measurements, scores):

    result = get_troubleshooting(prediction)

    st.divider()

    st.subheader("Intelligent Troubleshooting")

    col1, col2 = st.columns(2)

    col1.metric("Predicted Status", prediction)
    col2.metric("Fault Priority", result["severity"])

    if result["severity"] == "High":
        st.error(result["description"])

    elif result["severity"] == "Moderate":
        st.warning(result["description"])

    elif result["severity"] == "Low":
        st.success(result["description"])

    else:
        st.info(result["description"])

    st.subheader("Possible Causes")

    for cause in result["causes"]:
        st.markdown(f"- {cause}")

    st.subheader("Recommended Actions")

    for index, solution in enumerate(result["solutions"], 1):
        st.markdown(f"{index}. {solution}")

    st.caption(
        "Possible causes and priorities are rule-based suggestions, "
        "not confirmed network diagnoses."
    )

    # Generate downloadable report

    report = [
        "=" * 60,
        "NETDETECT AI - NETWORK DIAGNOSIS REPORT",
        "=" * 60,
        "",
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Predicted Network Status: {prediction}",
        f"Fault Priority: {result['severity']}",
        "",
        "NETWORK MEASUREMENTS",
        "-" * 60
    ]

    for name, value in measurements.items():

        display_value = "N/A" if pd.isna(value) else str(value)

        report.append(f"{name}: {display_value}")

    report.extend([
        "",
        "MODEL SCORES",
        "-" * 60,
        scores.to_string(index=False),
        "",
        "DESCRIPTION",
        "-" * 60,
        result["description"],
        "",
        "POSSIBLE CAUSES",
        "-" * 60
    ])

    for cause in result["causes"]:
        report.append(f"- {cause}")

    report.extend([
        "",
        "RECOMMENDED ACTIONS",
        "-" * 60
    ])

    for index, solution in enumerate(result["solutions"], 1):
        report.append(f"{index}. {solution}")

    report.extend([
        "",
        "IMPORTANT NOTE",
        "-" * 60,
        "The ML model was trained on synthetic network data.",
        "Predictions and model scores are experimental.",
        "Suggested causes are not confirmed root causes.",
        "",
        "Developed by Guduru Tharitha",
        "=" * 60
    ])

    report_text = "\n".join(report)

    st.divider()

    st.subheader("Download Diagnosis Report")

    st.download_button(
        label="Download Network Diagnosis Report",
        data=report_text,
        file_name="NetDetect_AI_Diagnosis_Report.txt",
        mime="text/plain",
        use_container_width=True,
        on_click="ignore"
    )