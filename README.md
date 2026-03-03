# 🛒 E-Commerce Customer Churn Prediction

## 🚀 Live Demo
👉 [Click here to try the live app](https://ecommerce-churn-prediction-pp7dpeucnld3djvt4mbykh.streamlit.app/)

![Status](https://img.shields.io/badge/Status-Live-brightgreen)
![Tools](https://img.shields.io/badge/Tools-Python%20%7C%20XGBoost%20%7C%20Streamlit-blue)
![AUC](https://img.shields.io/badge/AUC%20Score-99.88%25-orange)

---

## 🧩 Business Problem
An e-commerce company is losing customers to churn without knowing
who is at risk or why. This project builds a machine learning model
that predicts whether a customer will churn based on their behavior
and engagement patterns — and delivers real time predictions through
a live interactive web app.

---

## 🎯 Key Results

| Metric | Value |
|--------|-------|
| Model Used | XGBoost |
| AUC Score | 99.88% |
| Dataset Size | 5,630 customers |
| Features Used | 18 |
| #1 Churn Predictor | Tenure |
| Deployment | Streamlit Cloud |

---

## 💡 Key Findings

| # | Finding |
|---|---------|
| 1 | Tenure is the #1 predictor — new customers churn the most |
| 2 | Low satisfaction score strongly predicts churn |
| 3 | Customers who complained are significantly more likely to churn |
| 4 | Low cashback amount correlates with higher churn risk |

---

## 🛠️ Tools & Technologies

- **Language:** Python
- **ML Model:** XGBoost + Random Forest
- **Web App:** Streamlit
- **Data Processing:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Deployment:** Streamlit Cloud
- **Dataset:** Kaggle E-Commerce Dataset (5,630 customers)

---

## 📁 Project Structure
```
ecommerce-churn-prediction/
│
├── app.py                          ← Streamlit web app
├── churn_model.pkl                 ← Trained XGBoost model
├── feature_columns.pkl             ← Feature columns for prediction
├── requirements.txt                ← Python dependencies
├── ecommerce_churn_analysis.ipynb  ← Full analysis notebook
├── E Commerce.xlsx                 ← Raw dataset
├── eda_charts.png                  ← EDA visualizations
├── feature_importance.png          ← Feature importance chart
└── confusion_matrix.png            ← Model evaluation chart
```

---

## 🚀 How to Run Locally

1. Clone the repository
2. Install dependencies:
```
pip install -r requirements.txt
```
3. Run the app:
```
streamlit run app.py
```

---

## 📬 Contact

**Author:** Sanskriti
**GitHub:** https://github.com/Sanskriti727
