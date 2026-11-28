# Logistics-Data-Collection-and-Cleaning


│
├── README.md
│
├── Week_1_Data_Collection_Cleaning/
│   ├── Week_1_Report.pdf
│   └── Week_1_Notebook.ipynb
│
├── Week_2_EDA/
│   ├── Week_2_EDA_Report.pdf
│   └── Logistics_EDA.ipynb
│
└── Week_3_Demand_Forecasting/
    │
    ├── Week_3_Demand_Forecasting_Report.pdf
    ├── Demand_Forecasting.ipynb
    ├── requirements.txt
    │
    └── visualizations/
        ├── 01_historical_demand.png
        ├── 02_actual_vs_predicted.png
        ├── 03_feature_importance.png
        └── 04_future_demand_forecast.png

    
# Week 3: Predictive Modeling for Demand Forecasting in Logistics

## Project Overview

This project focuses on developing a Machine Learning model to forecast daily order demand in the logistics industry using historical e-commerce transaction data.

The objective is to identify demand patterns, engineer relevant features, train a predictive model, and evaluate its performance.

## Dataset

**Brazilian E-Commerce Public Dataset by Olist – Kaggle**

The project uses historical order purchase timestamps to calculate daily order demand.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Random Forest Regression
- Google Colab / Jupyter Notebook

## Project Workflow

1. Dataset collection and loading.
2. Data preprocessing.
3. Daily demand calculation.
4. Exploratory analysis of historical demand.
5. Feature engineering.
6. Chronological train-test splitting.
7. Random Forest model development.
8. Model training and prediction.
9. Model evaluation.
10. Actual vs. predicted visualization.
11. Seven-day future demand forecasting.

## Feature Engineering

The following features were developed:

- Day of the week
- Month
- Day of the year
- Weekend indicator
- Lag 1, Lag 7, Lag 14 and Lag 28
- Seven-day rolling average
- Twenty-eight-day rolling average

## Model Used

**Random Forest Regressor**

The model was selected because it can capture nonlinear patterns and relationships between historical demand and calendar-based features.

## Evaluation Metrics

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Mean Absolute Percentage Error (MAPE)
- Weighted Absolute Percentage Error (WAPE)
- R-squared Score

The Random Forest model is also compared against a seasonal naive baseline.

## Business Applications

- Demand forecasting
- Inventory planning
- Warehouse capacity management
- Transportation planning
- Logistics resource allocation

## Project Outcomes

This project demonstrates the application of Machine Learning and predictive analytics to logistics demand forecasting.

**Note:** Actual model evaluation results and visualizations should be added after executing the notebook.

## Future Scope

- XGBoost forecasting
- SARIMA time-series modeling
- Product-category demand forecasting
- Regional demand forecasting
- Streamlit forecasting dashboard
- Model deployment
