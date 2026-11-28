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

# Week 5 : Logistics-Operations-Simulation-Scenario-Analysis
# 🚚 Logistics Operations Simulation and Scenario Analysis Using Python

## 📌 Project Overview

This project focuses on developing a Python-based simulation model to analyze logistics operations under different operational conditions.

The project uses Monte Carlo simulation to evaluate how changes in traffic conditions, delivery routes, fleet size, and service time influence logistics performance.

The objective is to identify opportunities for reducing operational costs, improving delivery performance, optimizing fleet utilization, and increasing overall logistics efficiency.

## 🎯 Project Objectives

1. Develop a logistics simulation model using Python.
2. Simulate different delivery and transportation scenarios.
3. Analyze delivery delays and on-time delivery performance.
4. Evaluate fuel consumption and transportation distance.
5. Compare operational costs across different scenarios.
6. Identify opportunities for logistics optimization.
7. Generate statistical summaries and visualizations.
8. Provide data-driven business recommendations.

## 🏢 Business Problem

Logistics companies face several operational challenges:

- Increasing transportation costs.
- Inefficient delivery routes.
- Traffic-related delays.
- High fuel consumption.
- Poor vehicle utilization.
- Delivery scheduling problems.

This project addresses these challenges through simulation and scenario analysis.

## 🛠️ Technologies Used

| Technology | Application |
|---|---|
| Python | Simulation development |
| NumPy | Random number generation |
| Pandas | Data processing |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Monte Carlo Simulation | Scenario simulation |
| Statistical Analysis | Performance evaluation |

## 📊 Simulation Parameters

The simulation uses the following assumptions:

| Parameter | Value |
|---|---:|
| Daily Customer Orders | 80 |
| Initial Fleet Size | 10 Vehicles |
| Expanded Fleet Size | 12 Vehicles |
| Working Hours | 8 Hours |
| Average Vehicle Speed | 28 km/hour |
| Fuel Consumption | 0.12 litres/km |
| Simulation Iterations | 500 per scenario |
| Total Scenarios | 5 |

*Note: These are synthetic assumptions for educational simulation purposes, not actual logistics company data.*

## 🔍 Scenario Analysis

Five logistics scenarios are evaluated.

| Scenario | Fleet Size | Strategy |
|---|---:|---|
| Scenario 1 | 10 | Baseline Operations |
| Scenario 2 | 10 | Peak Traffic Conditions |
| Scenario 3 | 10 | Route Optimization |
| Scenario 4 | 12 | Fleet Expansion |
| Scenario 5 | 12 | Integrated Improvement |

### Scenario 1: Baseline Operations

Simulates normal logistics operations with 10 delivery vehicles.

### Scenario 2: Peak Traffic

Evaluates the impact of increased traffic conditions on delivery performance.

### Scenario 3: Route Optimization

Simulates reduced travel distance through improved delivery routing.

### Scenario 4: Fleet Expansion

Evaluates the impact of increasing the delivery fleet from 10 to 12 vehicles.

### Scenario 5: Integrated Improvement

Combines route optimization, fleet expansion, and reduced service time.

## ⚙️ Methodology

The project follows these steps:

1. Define logistics parameters and constraints.
2. Develop a simulation model.
3. Introduce random operational variations.
4. Execute 500 simulation iterations per scenario.
5. Calculate logistics performance metrics.
6. Perform statistical analysis.
7. Compare different scenarios.
8. Generate visualizations.
9. Develop business recommendations.

## 📈 Key Performance Indicators (KPIs)

The simulation evaluates:

- Average Transportation Distance.
- On-Time Delivery Percentage.
- Number of Late Deliveries.
- Fuel Consumption.
- Vehicle Overtime.
- Operational Cost Index.

## 📊 Data Visualizations

The project generates six visualizations:

1. On-Time Delivery Performance Comparison.
2. Fuel Consumption Analysis.
3. Operational Cost Comparison.
4. Delivery Delay Distribution.
5. Vehicle Overtime Comparison.
6. Logistics Performance Correlation Analysis.

## 📁 Project Structure

```text
Logistics-Operations-Simulation-Scenario-Analysis/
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
```

## ▶️ How to Run the Project

### Step 1: Clone Repository

```bash
git clone https://github.com/YOUR-USERNAME/Logistics-Operations-Simulation-Scenario-Analysis.git
```

### Step 2: Navigate to Project

```bash
cd Logistics-Operations-Simulation-Scenario-Analysis
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Execute Python Code

```bash
python logistics_simulation.py
```

### Step 5: Analyze Results

The program generates:

- Simulation results.
- Scenario comparison.
- Descriptive statistics.
- Performance visualizations.

## 💡 Business Recommendations

Based on the simulation framework, the following strategies can be evaluated:

1. Implement route optimization to reduce transportation distance.
2. Monitor traffic conditions to improve delivery scheduling.
3. Evaluate fleet expansion based on demand and capacity.
4. Improve warehouse loading and dispatch processes.
5. Monitor fuel consumption and vehicle overtime.
6. Combine operational improvements to increase efficiency.

Actual recommendations should be finalized after reviewing the generated simulation results.

## ⚠️ Limitations

- The simulation uses synthetic operational assumptions.
- Delivery routes are simplified rather than geographically optimized.
- Vehicle allocation is assumed to be balanced.
- The delivery-delay probability is illustrative.
- The operational cost is an index, not actual currency.
- Real-world validation would require historical logistics data.

## 🎓 Learning Outcomes

Through this project, I developed practical experience in:

- Python Programming.
- Monte Carlo Simulation.
- Scenario Analysis.
- Statistical Analysis.
- Data Visualization.
- Logistics Analytics.
- Business Decision-Making.
- Operational Performance Evaluation.

## 👨‍💻 Author

**Shreyas Rastogi**

Data Science and AI | Python | Machine Learning | Data Analytics

## 📌 Project Information

**Project:** Week 5 Task – Simulation and Scenario Analysis for Logistics Operations

**Domain:** Logistics and Supply Chain Analytics

**Project Type:** Simulation and Data Analytics

**Programming Language:** Python

**Status:** Educational project

---

If you find this project useful, feel free to explore the repository.

    └── Week5_Logistics_Simulation_Report.docx
