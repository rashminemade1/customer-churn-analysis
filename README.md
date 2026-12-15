# Customer Churn Analysis & Prediction

An end-to-end data analysis project that finds why telecom customers leave and predicts who is at risk of churning. It covers data cleaning, exploratory analysis, machine learning models, and an interactive Streamlit dashboard.

**Dataset:** Telco Customer Churn (Kaggle), 7,032 customers, 20 features, 26.6% churn rate.
**Tools:** Python, pandas, seaborn, scikit-learn, Plotly, Streamlit, Google Colab.

## Key findings
- Month-to-month customers churn at 42.7%, compared with 11.3% on one-year and 2.8% on two-year contracts.
- Churners leave early: median tenure is 10 months for churned customers versus 38 months for those who stayed.
- Fiber optic customers churn at 41.9% (DSL: 19.0%).
- Electronic check payers churn at 45.3%, versus 15-19% for other payment methods.
- Customers without tech support churn at 41.6% (with support: 15.2%), and those without online security churn at 41.8% (with it: 14.6%).

## Model results
Logistic regression (class-balanced) on a stratified 80/20 split:
- Recall (churners): 0.79
- Precision (churners): 0.49
- Accuracy: 0.73
- ROC-AUC: 0.835

The model is tuned for recall: it catches about 79% of customers who will leave, at the cost of some false alarms. This suits retention campaigns, where missing a churner costs more than a wasted offer.

## Recommendations
- Offer discounts to move month-to-month customers to annual contracts.
- Focus retention efforts on the first 10 months, when most churn happens.
- Bundle tech support and online security to reduce churn.
- Encourage automatic payments instead of electronic check.
- Investigate fiber optic service quality and pricing.

## Live dashboard
[https://customer-churn-analysis-zrjtqse4xzf7r4768swrpr.streamlit.app/]
