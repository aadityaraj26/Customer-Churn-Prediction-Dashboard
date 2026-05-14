import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(
    page_title="Customer Churn Dashboard",
    page_icon="📊",
    layout="wide"
)

model = joblib.load("model/churn_model.pkl")

st.markdown("""
<style>

[data-testid="stAppViewContainer"]{
    background-color:#0F172A;
    color:#E2E8F0;
}

[data-testid="stSidebar"]{
    background-color:#111827;
    border-right:1px solid rgba(255,255,255,0.06);
}

.main-title{
    font-size:38px;
    font-weight:700;
    color:#F8FAFC;
    margin-bottom:6px;
}

.subtitle{
    color:#94A3B8;
    font-size:16px;
    margin-bottom:30px;
}

.card{
    background:#1E293B;
    padding:22px;
    border-radius:14px;
    border:1px solid rgba(255,255,255,0.05);
}

.metric-title{
    color:#94A3B8;
    font-size:14px;
    margin-bottom:10px;
}

.metric-value{
    font-size:28px;
    font-weight:600;
    color:white;
}

.analytics-card{
    background:#1E293B;
    border-radius:14px;
    padding:22px;
    border:1px solid rgba(255,255,255,0.05);
}

.result-success{
    background:#163d2a;
    border-left:5px solid #22C55E;
    padding:18px;
    border-radius:12px;
    font-size:18px;
    font-weight:500;
    color:white;
}

.result-danger{
    background:#451a1a;
    border-left:5px solid #EF4444;
    padding:18px;
    border-radius:12px;
    font-size:18px;
    font-weight:500;
    color:white;
}

.risk-box{
    background:#1E293B;
    border-radius:12px;
    padding:16px;
    font-size:18px;
    font-weight:500;
    border:1px solid rgba(255,255,255,0.05);
    color:white;
}

div.stButton > button {
    background:#2563EB;
    color:white;
    border:none;
    border-radius:10px;
    height:48px;
    font-size:16px;
    font-weight:600;
    transition:0.2s ease;
    width:100%;
}

div.stButton > button:hover {
    background:#1D4ED8;
    transform:translateY(-1px);
    cursor:pointer;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">Customer Churn Prediction Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Telecom customer retention and churn risk analytics</div>',
    unsafe_allow_html=True
)

st.sidebar.title("Customer Information")

gender = st.sidebar.selectbox(
    "Gender",
    ["Male", "Female"]
)

senior = st.sidebar.radio(
    "Senior Citizen",
    ["No", "Yes"]
)

partner = st.sidebar.radio(
    "Partner",
    ["No", "Yes"]
)

dependents = st.sidebar.radio(
    "Dependents",
    ["No", "Yes"]
)

tenure = st.sidebar.slider(
    "Tenure (Months)",
    0,
    72,
    12
)

monthly_charges = st.sidebar.slider(
    "Monthly Charges",
    0,
    200,
    50
)

total_charges = st.sidebar.slider(
    "Total Charges",
    0,
    10000,
    500
)

internet_service = st.sidebar.selectbox(
    "Internet Service",
    ["DSL", "Fiber optic", "No"]
)

contract = st.sidebar.selectbox(
    "Contract Type",
    ["Month-to-month", "One year", "Two year"]
)

payment_method = st.sidebar.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer",
        "Credit card"
    ]
)

tab1, tab2, tab3 = st.tabs([
    "Dashboard",
    "Prediction",
    "Analytics"
])

with tab1:

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            <div class="metric-title">Model Accuracy</div>
            <div class="metric-value">79%</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <div class="metric-title">ML Algorithm</div>
            <div class="metric-value">Random Forest</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            <div class="metric-title">Project Type</div>
            <div class="metric-value">Classification</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    left_col, right_col = st.columns([1,1])

    with left_col:

        st.markdown("""
        <div class="analytics-card">
        <h3>Customer Churn Distribution</h3>
        </div>
        """, unsafe_allow_html=True)

        churned = 1869
        retained = 5174

        fig = go.Figure(data=[go.Pie(
            labels=["Retained", "Churned"],
            values=[retained, churned],
            hole=.60,
            marker_colors=["#22C55E", "#EF4444"]
        )])

        fig.update_layout(
            paper_bgcolor="#1E293B",
            plot_bgcolor="#1E293B",
            font_color="white",
            height=420
        )

        st.plotly_chart(fig, use_container_width=True)

    with right_col:

        st.markdown("""
        <div class="analytics-card">
        <h3>Business Insights</h3>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        st.success("73.5% customers are retained successfully.")

        st.warning(
            "Month-to-month contracts show highest churn risk."
        )

        st.info(
            "Fiber optic users show higher churn probability."
        )

        st.metric(
            label="Estimated Customer Lifetime",
            value=f"{72 - tenure} Months"
        )

with tab2:

    st.subheader("Customer Churn Prediction")

    st.write(
        "Analyze customer behavior and predict churn probability."
    )

    if st.button("Predict Customer Churn"):

        input_dict = {
            'SeniorCitizen': 1 if senior == "Yes" else 0,
            'tenure': tenure,
            'MonthlyCharges': monthly_charges,
            'TotalCharges': total_charges,
            'gender_Male': 1 if gender == "Male" else 0,
            'Partner_Yes': 1 if partner == "Yes" else 0,
            'Dependents_Yes': 1 if dependents == "Yes" else 0,
            'InternetService_Fiber optic': 1 if internet_service == "Fiber optic" else 0,
            'InternetService_No': 1 if internet_service == "No" else 0,
            'Contract_One year': 1 if contract == "One year" else 0,
            'Contract_Two year': 1 if contract == "Two year" else 0,
            'PaymentMethod_Credit card (automatic)': 1 if payment_method == "Credit card" else 0,
            'PaymentMethod_Electronic check': 1 if payment_method == "Electronic check" else 0,
            'PaymentMethod_Mailed check': 1 if payment_method == "Mailed check" else 0
        }

        input_df = pd.DataFrame([input_dict])

        all_columns = pd.DataFrame(
            columns=model.feature_names_in_
        )

        input_df = pd.concat(
            [all_columns, input_df],
            ignore_index=True
        ).fillna(0)

        input_df = input_df[
            model.feature_names_in_
        ]

        prediction = model.predict(input_df)

        probability = model.predict_proba(input_df)[0][1]

        gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=probability * 100,
            title={'text': "Churn Probability"},
            gauge={
                'axis': {'range': [0, 100]},
                'bar': {'color': "#2563EB"},
                'steps': [
                    {'range': [0, 30], 'color': "#14532D"},
                    {'range': [30, 70], 'color': "#78350F"},
                    {'range': [70, 100], 'color': "#7F1D1D"}
                ]
            }
        ))

        gauge.update_layout(
            paper_bgcolor="#0F172A",
            font_color="white",
            height=350
        )

        st.plotly_chart(gauge, use_container_width=True)

        if probability < 0.30:
            risk = "Low Risk"

        elif probability < 0.70:
            risk = "Medium Risk"

        else:
            risk = "High Risk"

        st.markdown(
            f'<div class="risk-box">Customer Risk Level: {risk}</div>',
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        if prediction[0] == 1:
            st.markdown(
                '<div class="result-danger">Customer is likely to churn.</div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                '<div class="result-success">Customer is not likely to churn.</div>',
                unsafe_allow_html=True
            )

with tab3:

    st.subheader("Customer Analytics")

    contract_df = pd.DataFrame({
        "Contract Type": [
            "Month-to-month",
            "One year",
            "Two year"
        ],
        "Churn Rate": [42, 11, 3]
    })

    fig_bar = px.bar(
        contract_df,
        x="Contract Type",
        y="Churn Rate",
        color="Contract Type",
        title="Churn Rate by Contract Type"
    )

    fig_bar.update_layout(
        paper_bgcolor="#1E293B",
        plot_bgcolor="#1E293B",
        font_color="white"
    )

    st.plotly_chart(fig_bar, use_container_width=True)

    internet_df = pd.DataFrame({
        "Service": ["Fiber optic", "DSL", "No Internet"],
        "Risk": [45, 18, 5]
    })

    fig_pie = px.pie(
        internet_df,
        names="Service",
        values="Risk",
        title="Churn Risk by Internet Service"
    )

    fig_pie.update_layout(
        paper_bgcolor="#1E293B",
        plot_bgcolor="#1E293B",
        font_color="white"
    )

    st.plotly_chart(fig_pie, use_container_width=True)

st.markdown("---")

st.caption(
    "Built using Python, Streamlit, Scikit-learn, and Plotly"
)