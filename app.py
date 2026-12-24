import streamlit as st
import pandas as pd
import numpy as np
from diagnosis_dashboard import show_diagnosis

from pathlib import Path
from fault_predictor import predict_fault


ROOT = Path(__file__).resolve().parent


# Page configuration
st.set_page_config(

    page_title="NetDetect AI",

    page_icon="🌐",

    layout="wide"

)


# Custom styling
st.markdown("""
<style>

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
}

[data-testid="stMetric"] {
    background-color: #142235;
    border: 1px solid #334155;
    padding: 18px;
    border-radius: 12px;
    color: #f1f5f9;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: #f1f5f9;
}

</style>
""", unsafe_allow_html=True)


# Sample network scenarios
SCENARIOS = {

    "Normal Network": [
        20, 0, 3, 15, 100, 100, 40
    ],

    "High Latency": [
        350, 2, 25, 50, 100, 70, 30
    ],

    "Packet Loss": [
        100, 30, 55, 80, 80, 30, 10
    ],

    "DNS Failure": [
        30, 0, 4, None, 0, 90, 35
    ],

    "Network Congestion": [
        220, 8, 80, 120, 90, 5, 2
    ],

    "Manual Input": [
        None, None, None, None,
        None, None, None
    ]

}


# Sidebar
with st.sidebar:

    st.title("🌐 NetDetect AI")

    st.caption(
        "Intelligent Network Fault Diagnosis"
    )

    st.divider()

    st.subheader("Technologies")

    st.write("""
    - Python
    - Machine Learning
    - Random Forest
    - Scikit-learn
    - Pandas
    - Streamlit
    - Network Diagnostics
    """)

    st.divider()

    st.caption(
        "Developed by Guduru Tharitha"
    )


# Main heading
st.title("🌐 NetDetect AI")

st.write(
    "Network performance monitoring and "
    "machine learning-based fault prediction."
)

st.info(
    "This model was trained on synthetic network data. "
    "Predictions provide experimental guidance, "
    "not verified network diagnoses."
)


# Dashboard tabs
tab1, tab2, tab3, tab4 = st.tabs([

    "🔍 Fault Prediction",

    "📡 Network Monitoring",

    "📊 Model Performance",

    "📘 About Project"

])


# TAB 1: Fault Prediction
with tab1:

    st.header("Network Fault Prediction")


    scenario = st.selectbox(

        "Choose a network scenario",

        list(SCENARIOS.keys())

    )


    values = [float(v) if v is not None else None for v in SCENARIOS[scenario]]


    with st.form(
        "prediction_form_" + scenario
    ):

        col1, col2, col3 = st.columns(3)


        with col1:

            latency = st.number_input(

                "Latency (ms)",

                min_value=0.0,

                value=values[0],

                key=scenario + "_latency"

            )


            jitter = st.number_input(

                "Jitter (ms)",

                min_value=0.0,

                value=values[2],

                key=scenario + "_jitter"

            )


        with col2:

            loss = st.number_input(

                "Packet Loss (%)",

                min_value=0.0,

                max_value=100.0,

                value=values[1],

                key=scenario + "_loss"

            )


            dns_response = st.number_input(

                "DNS Response Time (ms)",

                min_value=0.0,

                value=values[3],

                key=scenario + "_dns_time"

            )


        with col3:

            dns_success = st.number_input(

                "DNS Success Rate (%)",

                min_value=0.0,

                max_value=100.0,

                value=values[4],

                key=scenario + "_dns_success"

            )


            download = st.number_input(

                "Download Speed (Mbps)",

                min_value=0.0,

                value=values[5],

                key=scenario + "_download"

            )


        upload = st.number_input(

            "Upload Speed (Mbps)",

            min_value=0.0,

            value=values[6],

            key=scenario + "_upload"

        )


        submitted = st.form_submit_button(

            "🔍 Analyze Network",

            type="primary",

            use_container_width=True

        )


    if submitted:

        data = {

            "latency_ms": latency,

            "packet_loss_percent": loss,

            "jitter_ms": jitter,

            "dns_response_ms": dns_response,

            "dns_success_percent": dns_success,

            "download_mbps": download,

            "upload_mbps": upload

        }


        try:

            prediction, scores = predict_fault(data)


            st.divider()

            st.header("AI Prediction Result")


            if prediction == "Normal Network":

                st.success(
                    f"🟢 {prediction}"
                )

            else:

                st.warning(
                    f"⚠️ {prediction}"
                )


            top_score = scores[
                "Model Score (%)"
            ].iloc[0]


            a, b, c = st.columns(3)


            a.metric(

                "Latency",

                f"{latency:.2f} ms"

            )


            b.metric(

                "Packet Loss",

                f"{loss:.2f}%"

            )


            c.metric(

                "Model Score",

                f"{top_score:.2f}%"

            )


            st.progress(
                float(top_score / 100)
            )


            st.subheader("Model Scores")


            st.bar_chart(

                scores.set_index(
                    "Network Status"
                )["Model Score (%)"]

            )


            st.dataframe(

                scores,

                hide_index=True,

                use_container_width=True

            )


            st.caption(
                "Model scores are estimates, "
                "not verified diagnostic confidence."
            )

            show_diagnosis(prediction, data, scores)

        except ValueError as error:

            st.warning(str(error))


        except FileNotFoundError:

            st.error(
                "Trained model not found."
            )


# TAB 2: Network Monitoring
with tab2:

    st.header("Network Monitoring History")


    st.write(
        "Upload a CSV file generated by "
        "the local network monitoring program."
    )


    uploaded_file = st.file_uploader(

        "Upload monitoring session data",

        type=["csv"]

    )


    if uploaded_file is not None:

        try:

            monitor_df = pd.read_csv(
                uploaded_file
            )


            required = [

                "icmp_success_percent",

                "dns_success_percent",

                "tcp_success_percent"

            ]


            if not all(
                col in monitor_df.columns
                for col in required
            ):

                st.error(
                    "Invalid monitoring CSV format."
                )


            elif monitor_df.empty:

                st.warning(
                    "The uploaded dataset is empty."
                )


            else:

                numeric = monitor_df[
                    required
                ].apply(
                    pd.to_numeric,
                    errors="coerce"
                )


                if (
                    numeric.isna().any().any()

                    or not numeric.ge(0).all().all()

                    or not numeric.le(100).all().all()
                ):

                    st.error(
                        "Invalid connectivity percentage values."
                    )


                else:

                    a, b, c = st.columns(3)


                    a.metric(

                        "Average ICMP Success",

                        f"{numeric[required[0]].mean():.2f}%"

                    )


                    b.metric(

                        "Average DNS Success",

                        f"{numeric[required[1]].mean():.2f}%"

                    )


                    c.metric(

                        "Average TCP Success",

                        f"{numeric[required[2]].mean():.2f}%"

                    )


                    st.subheader(
                        "Connectivity Trends"
                    )


                    numeric.index = range(
                        1, len(numeric) + 1
                    )


                    st.line_chart(numeric)


                    st.subheader(
                        "Monitoring Records"
                    )


                    st.dataframe(

                        monitor_df,

                        hide_index=True,

                        use_container_width=True

                    )


        except (
            ValueError,
            pd.errors.ParserError
        ):

            st.error(
                "Unable to read the uploaded CSV."
            )


    st.caption(

        "Run live_monitor.py on your own Windows "
        "computer to collect measurements. The "
        "website itself does not test your Wi-Fi."

    )


# TAB 3: Model Performance
with tab3:

    st.header("Machine Learning Performance")


    evaluation_path = (

        ROOT / "models/evaluation_results.csv"

    )


    comparison_path = (

        ROOT / "models/model_comparison.csv"

    )


    if evaluation_path.exists():

        evaluation = pd.read_csv(
            evaluation_path
        ).iloc[0]


        st.subheader(

            "Best Model: "
            + str(evaluation["Model"])

        )


        a, b, c, d = st.columns(4)


        a.metric(

            "Test Accuracy",

            f"{evaluation['Accuracy'] * 100:.2f}%"

        )


        b.metric(

            "Precision",

            f"{evaluation['Precision']:.4f}"

        )


        c.metric(

            "Recall",

            f"{evaluation['Recall']:.4f}"

        )


        d.metric(

            "F1 Score",

            f"{evaluation['F1 Score']:.4f}"

        )


    if comparison_path.exists():

        st.subheader("Model Comparison")


        comparison = pd.read_csv(
            comparison_path
        )


        st.dataframe(

            comparison,

            hide_index=True,

            use_container_width=True

        )


        st.bar_chart(

            comparison.set_index(
                "Model"
            )["Accuracy"] * 100

        )


    st.caption(

        "Evaluation results are based on "
        "held-out synthetic test data."

    )


    matrix_path = (

        ROOT /
        "visualizations/confusion_matrix.png"

    )


    if matrix_path.exists():

        st.subheader("Confusion Matrix")

        st.image(
            str(matrix_path),
            use_container_width=True
        )


    st.subheader("Exploratory Data Analysis")


    graph_files = [

        "class_distribution.png",

        "correlation_heatmap.png",

        "latency_analysis.png",

        "network_fault_distribution.png",

        "feature_distribution.png"

    ]


    for graph in graph_files:

        path = ROOT / "visualizations" / graph


        if path.exists():

            with st.expander(

                graph.replace(
                    ".png", ""
                ).replace(
                    "_", " "
                ).title()

            ):

                st.image(
                    str(path),
                    use_container_width=True
                )


# TAB 4: About Project
with tab4:

    st.header("About NetDetect AI")


    st.write(

        "NetDetect AI is an experimental machine "
        "learning system that analyzes network "
        "performance measurements and predicts "
        "likely network conditions."

    )


    st.subheader("Supported Network Classes")


    st.write("""

    - Normal Network

    - High Latency

    - Packet Loss

    - DNS Failure

    - Network Congestion

    """)


    st.subheader("Project Workflow")


    st.write("""

    1. Network measurement and dataset generation

    2. Data cleaning and preprocessing

    3. Exploratory data analysis

    4. Machine learning model training

    5. Model comparison and evaluation

    6. Network fault prediction

    """)


    st.subheader("Limitations")


    st.write("""

    - Training data is synthetic.

    - Network conditions can overlap.

    - ICMP traffic may be filtered.

    - Real-world diagnostic accuracy is not established.

    - Bandwidth measurements must be provided by the user.

    """)


st.divider()

st.caption(
    "Developed by Guduru Tharitha | NetDetect AI"
)