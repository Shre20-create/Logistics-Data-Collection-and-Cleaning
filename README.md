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


# Week 1:  Data Collection and Cleaning Strategies in Logistics

This project focuses on data collection, preprocessing, and cleaning using the Brazilian E-Commerce Public Dataset (Olist). The objective is to prepare raw logistics and e-commerce data for reliable analysis and future predictive modeling.

**Key Activities:**
- Imported and explored logistics datasets using Python.
- Inspected data structure, columns, and data types.
- Identified and handled missing values and duplicate records.
- Standardized column names and date-time formats.
- Validated data consistency and relationships across datasets.
- Analyzed order status, delivery duration, and freight costs.

**Tools & Technologies:**
Python | Pandas | NumPy | Jupyter Notebook

**Dataset:** Brazilian E-Commerce Public Dataset (Olist)

**Learning Outcome:** Developed practical skills in data preprocessing, data quality checks, data cleaning, and preparing structured datasets for exploratory data analysis.



# Week 2: Exploratory Data Analysis and Visualization of Logistics Data

## Project Overview

This project focuses on Exploratory Data Analysis (EDA) and visualization of logistics data using Python. The objective is to identify patterns, trends, relationships, and potential operational insights from e-commerce logistics data.

## Dataset

Brazilian E-Commerce Public Dataset by Olist.

The dataset includes:
- Orders
- Customers
- Products
- Sellers
- Payments
- Reviews
- Freight information
- Delivery dates

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

## Analysis Performed

1. Dataset exploration and descriptive statistics.
2. Order status distribution analysis.
3. Delivery-time distribution analysis.
4. Freight-cost distribution analysis.
5. Delivery-time comparison using box plots.
6. Product price versus freight-cost analysis.
7. Monthly order trend analysis.
8. Correlation analysis using heatmaps.

## Key Logistics Metrics

- Average delivery time
- Late delivery percentage
- Average freight cost
- Average order value
- Monthly order volume

## Visualizations

The project includes histograms, count plots, box plots, scatter plots, line charts, and correlation heatmaps.

## Business Applications

The analysis can support:
- Delivery performance monitoring.
- Transportation cost analysis.
- Demand and capacity planning.
- Logistics performance improvement.
- Data-driven operational decisions.

## Project Learning Outcomes

This project helped develop practical skills in Python-based EDA, statistical analysis, data visualization, and business insight generation.

## Dataset Source

Brazilian E-Commerce Public Dataset by Olist – Kaggle.

**Note:** Dataset-specific findings and numerical metrics should be added after executing the notebook and validating the results.


    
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


# Week 4 : Supply Chain Network Optimization Using Python

This project focuses on optimizing a hypothetical logistics supply chain network using Python and Linear Programming. The objective is to minimize total transportation costs while satisfying customer demand, plant supply limitations, route capacity constraints, and delivery-time requirements.

### Key Activities
- Designed a hypothetical supply chain network with 3 manufacturing plants and 4 distribution centres.
- Formulated a transportation optimization problem using Linear Programming.
- Defined decision variables, objective functions, and operational constraints.
- Implemented the optimization model using SciPy.
- Calculated optimal shipment quantities across transportation routes.
- Evaluated transportation costs and average transit times.
- Performed scenario analysis by reducing Plant B's production capacity.
- Analyzed cost changes and alternative shipment allocations.

### Technologies Used
- Python
- NumPy
- SciPy
- Linear Programming
- Supply Chain Optimization
- Jupyter Notebook

### Key Results
- Base-case transportation cost: 5,350 cost units.
- Disruption-case transportation cost: 5,550 cost units.
- Base-case average transit time: 2.35 days.
- Disruption-case average transit time: 2.50 days.
### Learning Outcomes
Developed practical knowledge of mathematical optimization, logistics network planning, resource allocation, constraint modeling, and scenario-based decision-making.

**Note:** The project uses hypothetical data for educational purposes. Cost values are illustrative, not actual currency.

# Week 5 : Logistics-Operations-Simulation-Scenario-Analysis/
│
├── README.md
├── logistics_simulation.py
├── requirements.txt
│
├── data/
│   ├── simulation_results.csv
│   ├── scenario_analysis.csv
│   └── descriptive_statistics.csv
│
├── visualizations/
│   ├── on_time_delivery.png
│   ├── fuel_consumption.png
│   ├── operational_cost.png
│   ├── delivery_delays.png
│   ├── vehicle_overtime.png
│   └── correlation_analysis.png
│
└── report/
    └── Week5_Logistics_Simulation_Report.docx
