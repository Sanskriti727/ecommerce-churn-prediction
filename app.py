import streamlit as st
import pickle
import numpy as np
import pandas as pd

# --- Page Config ---
st.set_page_config(
    page_title="Customer Churn Predictor",
    page_icon="🛒",
    layout="wide"
)

# --- Load Model ---
with open('churn_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('feature_columns.pkl', 'rb') as f:
    feature_columns = pickle.load(f)

# --- Custom CSS ---
st.markdown("""
<style>
    .main { background-color: #1a1a2e; }
    .stApp { background-color: #1a1a2e; }
    .title-text {
        font-size: 42px;
        font-weight: bold;
        color: #00d4aa;
        text-align: center;
    }
    .subtitle-text {
        font-size: 16px;
        color: #ffffff;
        text-align: center;
    }
    .metric-card {
        background-color: #16213e;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #00d4aa;
        text-align: center;
    }
    .churn-high {
        background-color: #e74c3c;
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        font-size: 24px;
        font-weight: bold;
    }
    .churn-low {
        background-color: #2ecc71;
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        font-size: 24px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown('<p class="title-text">🛒 E-Commerce Customer Churn Predictor</p>', 
            unsafe_allow_html=True)
st.markdown('<p class="subtitle-text">Enter customer details below to predict churn probability</p>', 
            unsafe_allow_html=True)
st.markdown("---")

# --- Input Form ---
st.subheader("📋 Customer Details")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**Account Information**")
    tenure = st.slider("Tenure (months)", 0, 60, 12,
        help="How long the customer has been with the company")
    city_tier = st.selectbox("City Tier", [1, 2, 3],
        help="1=Metro, 2=Tier2, 3=Tier3 city")
    warehouse_to_home = st.slider("Warehouse to Home Distance (km)", 5, 130, 30)
    number_of_address = st.slider("Number of Addresses", 1, 20, 3)
    days_since_last_order = st.slider("Days Since Last Order", 0, 46, 5)

with col2:
    st.markdown("**Preferences & Behavior**")
    preferred_login_device = st.selectbox("Preferred Login Device",
        ["Mobile Phone", "Computer", "Tablet"])
    preferred_payment_mode = st.selectbox("Preferred Payment Mode",
        ["Debit Card", "Credit Card", "E wallet", "UPI", "Cash on Delivery", "COD"])
    preferred_order_cat = st.selectbox("Preferred Order Category",
        ["Laptop & Accessory", "Mobile", "Mobile Phone", "Fashion", "Grocery", "Others"])
    gender = st.selectbox("Gender", ["Male", "Female"])
    marital_status = st.selectbox("Marital Status", ["Single", "Married", "Divorced"])

with col3:
    st.markdown("**Engagement Metrics**")
    hour_spend_on_app = st.slider("Hours Spent on App (daily)", 0, 5, 2)
    number_of_device = st.slider("Number of Devices Registered", 1, 6, 2)
    satisfaction_score = st.slider("Satisfaction Score", 1, 5, 3)
    complain = st.selectbox("Has Complained?", ["No", "Yes"])
    order_amount_hike = st.slider("Order Amount Hike from Last Year (%)", 11, 26, 15)
    coupon_used = st.slider("Coupons Used", 0, 16, 2)
    order_count = st.slider("Order Count", 1, 16, 3)
    cashback_amount = st.slider("Cashback Amount ($)", 0, 325, 150)

st.markdown("---")

# --- Predict Button ---
if st.button("🔮 Predict Churn", use_container_width=True):

    # Encode categorical inputs
    device_map = {"Mobile Phone": 0, "Computer": 1, "Tablet": 2}
    payment_map = {"Debit Card": 0, "Credit Card": 1, "E wallet": 2, 
                   "UPI": 3, "Cash on Delivery": 4, "COD": 4}
    order_cat_map = {"Laptop & Accessory": 0, "Mobile": 1, "Mobile Phone": 2,
                     "Fashion": 3, "Grocery": 4, "Others": 5}
    gender_map = {"Male": 1, "Female": 0}
    marital_map = {"Single": 2, "Married": 1, "Divorced": 0}
    complain_map = {"No": 0, "Yes": 1}

    # Build input array
    input_data = pd.DataFrame([[
        tenure,
        device_map[preferred_login_device],
        city_tier,
        warehouse_to_home,
        payment_map[preferred_payment_mode],
        gender_map[gender],
        hour_spend_on_app,
        number_of_device,
        order_cat_map[preferred_order_cat],
        satisfaction_score,
        marital_map[marital_status],
        number_of_address,
        complain_map[complain],
        order_amount_hike,
        coupon_used,
        order_count,
        days_since_last_order,
        cashback_amount
    ]], columns=feature_columns)

    # Make prediction
    churn_prob = model.predict_proba(input_data)[0][1] * 100
    churn_pred = model.predict(input_data)[0]

    # --- Results ---
    st.subheader("🎯 Prediction Results")
    res_col1, res_col2, res_col3 = st.columns(3)

    with res_col1:
        if churn_pred == 1:
            st.markdown(f'<div class="churn-high">⚠️ HIGH CHURN RISK<br>{churn_prob:.1f}% probability</div>',
                unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="churn-low">✅ LOW CHURN RISK<br>{churn_prob:.1f}% probability</div>',
                unsafe_allow_html=True)

    with res_col2:
        st.metric("Churn Probability", f"{churn_prob:.1f}%")
        st.metric("Tenure", f"{tenure} months")
        st.metric("Satisfaction Score", f"{satisfaction_score}/5")

    with res_col3:
        st.subheader("💡 Recommendations")
        if churn_prob > 70:
            st.error("🚨 Immediate Action Required!")
            st.write("→ Offer personalized discount immediately")
            st.write("→ Assign dedicated customer success manager")
            st.write("→ Send re-engagement campaign within 24 hours")
        elif churn_prob > 40:
            st.warning("⚠️ Monitor This Customer Closely")
            st.write("→ Send cashback or coupon offer")
            st.write("→ Request feedback via survey")
            st.write("→ Highlight new features or products")
        else:
            st.success("✅ Customer Looks Healthy!")
            st.write("→ Continue regular engagement")
            st.write("→ Consider upsell opportunities")
            st.write("→ Enroll in loyalty program")

    # --- Churn Risk Gauge ---
    st.subheader("📊 Churn Risk Gauge")
    gauge_col1, gauge_col2 = st.columns([3,1])
    with gauge_col1:
        st.progress(int(churn_prob))
    with gauge_col2:
        st.write(f"**{churn_prob:.1f}%**")

# --- Footer ---
st.markdown("---")
st.markdown("""
<p style='text-align:center; color:#666; font-size:12px'>
Built with Python, XGBoost & Streamlit | 
E-Commerce Churn Prediction Model | AUC Score: 0.9988
</p>
""", unsafe_allow_html=True)

