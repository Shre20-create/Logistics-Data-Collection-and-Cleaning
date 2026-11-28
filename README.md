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

# 🚚 Week 6: Integrated Data Science Project for Logistics Efficiency Improvement

## 📌 Project Overview

This project focuses on developing an end-to-end Data Science solution to improve logistics and supply chain efficiency using Python, Machine Learning, Exploratory Data Analysis (EDA), Predictive Modeling, and Optimization Techniques.

The project uses the Brazilian E-Commerce Public Dataset by Olist to analyze historical logistics operations, identify delivery inefficiencies, forecast future demand, and optimize regional delivery capacity allocation.

The primary objective is to demonstrate how multiple Data Science techniques can be integrated to solve real-world logistics challenges and support data-driven business decisions.

---

## 🎯 Project Objectives

- Perform data cleaning and preprocessing.
- Integrate multiple logistics-related datasets.
- Conduct Exploratory Data Analysis (EDA).
- Analyze customer demand and regional distribution.
- Identify delivery delays and freight cost patterns.
- Develop a Machine Learning model for demand forecasting.
- Evaluate model performance using statistical metrics.
- Implement logistics capacity optimization using Linear Programming.
- Generate visualizations and actionable business recommendations.

---

## 🏢 Business Problem

Logistics companies face several operational challenges:

1. Unpredictable customer demand.
2. Inefficient delivery planning.
3. High transportation and freight costs.
4. Regional delivery delays.
5. Poor resource allocation.
6. Insufficient delivery capacity.
7. Inefficient inventory and supply chain planning.

This project addresses these challenges by integrating historical data analysis, demand forecasting, and mathematical optimization.

---

## 📂 Dataset Information

**Dataset:** Brazilian E-Commerce Public Dataset by Olist

**Source:** Kaggle

Dataset Link:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The dataset contains approximately 100,000 orders from a Brazilian e-commerce marketplace.

### Datasets Used

| Dataset | Description |
|---|---|
| Orders | Order status and timestamps |
| Order Items | Products, sellers, prices, freight |
| Customers | Customer location information |
| Products | Product category and characteristics |
| Sellers | Seller information and location |
| Payments | Payment types and transaction values |

---

## 🛠️ Technologies and Libraries

| Technology | Application |
|---|---|
| Python | Programming and analysis |
| Pandas | Data manipulation |
| NumPy | Numerical computation |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| Random Forest | Demand forecasting |
| SciPy | Mathematical optimization |
| Linear Programming | Capacity allocation |
| Google Colab | Development environment |

---

## 🔄 Project Workflow

The project follows an end-to-end Data Science workflow:

```text
Raw Dataset
     |
     ▼
Data Acquisition
     |
     ▼
Data Cleaning & Preprocessing
     |
     ▼
Data Integration
     |
     ▼
Exploratory Data Analysis
     |
     ▼
Feature Engineering
     |
     ▼
Demand Forecasting
     |
     ▼
Model Evaluation
     |
     ▼
Future Demand Prediction
     |
     ▼
Logistics Optimization
     |
     ▼
Business Insights
     |
     ▼
Final Recommendations
```

---

## 🧹 1. Data Cleaning and Preprocessing

The first stage focuses on preparing the raw datasets for analysis.

### Activities Performed

- Loaded multiple CSV datasets.
- Identified missing values.
- Removed duplicate records.
- Converted timestamp columns into datetime format.
- Handled incomplete delivery records.
- Filtered invalid delivery timestamps.
- Merged orders, customers, products, sellers, and order items.
- Created an order-level analytical dataset.
- Calculated delivery duration and delivery delays.

### Key Features Created

| Feature | Description |
|---|---|
| Delivery Days | Actual delivery duration |
| Delivery Delay Days | Difference between actual and estimated delivery |
| Is Delayed | Delivery delay indicator |
| Freight Value | Shipping cost |
| Total Items | Number of items per order |
| Customer State | Customer's geographical region |

---

## 📊 2. Exploratory Data Analysis (EDA)

EDA is performed to understand historical logistics performance and identify operational inefficiencies.

### Analysis Performed

1. Daily order demand analysis.
2. Monthly demand trends.
3. Regional demand distribution.
4. Delivery delay analysis.
5. Freight cost distribution.
6. Regional delivery performance.
7. Average delivery time analysis.

### Key Questions

- Which regions generate the highest demand?
- How does customer demand change over time?
- What percentage of orders experience delivery delays?
- Which regions have higher average freight costs?
- What are the major patterns in delivery performance?

---

## 🤖 3. Predictive Modeling – Demand Forecasting

A Machine Learning model is developed to forecast future daily logistics demand.

### Selected Algorithm

Random Forest Regressor.

### Features Used

- Day
- Month
- Day of Week
- Day of Year
- Lag 1
- Lag 7
- Lag 14
- Lag 28
- Rolling Mean 7
- Rolling Mean 28

### Model Development

- Feature engineering.
- Chronological training and testing split.
- Model training.
- Demand prediction.
- Comparison against a seasonal-naive baseline.

### Model Evaluation Metrics

| Metric | Purpose |
|---|---|
| MAE | Mean Absolute Error |
| RMSE | Root Mean Squared Error |
| MAPE | Mean Absolute Percentage Error |
| WAPE | Weighted Absolute Percentage Error |
| R² Score | Model explanatory performance |

The model is evaluated using historical data that occurs after the training period.

---

## 🔮 4. Future Demand Forecasting

The trained model predicts logistics demand for the next seven days.

The forecasting process uses historical demand patterns and recursively updates lag and rolling-average features.

### Expected Output

- Forecast date.
- Predicted daily orders.
- Total predicted demand.

The forecast can support logistics capacity planning and resource allocation.

---

## ⚙️ 5. Logistics Optimization

Linear Programming is implemented using SciPy's `linprog` function.

### Optimization Objective

Minimize estimated logistics allocation costs while accounting for unmet regional demand.

### Decision Variables

- Regional delivery capacity allocation.
- Unmet regional demand.

### Constraints

- Regional allocation cannot exceed forecast demand.
- Total allocated capacity cannot exceed available capacity.
- Allocations and unmet demand must be non-negative.
- Allocated capacity plus unmet demand must equal regional demand.

### Optimization Inputs

- Forecast demand.
- Historical regional demand shares.
- Average regional freight cost.
- Assumed total delivery capacity.
- Shortage penalty.

### Expected Outputs

- Regional forecast demand.
- Optimized capacity allocation.
- Unmet demand.
- Regional fulfillment percentage.
- Minimum estimated objective cost.

**Note:** This is a capacity allocation optimization model, not a geographic vehicle-routing model. Freight value is used as an illustrative cost proxy.

---

## 📈 6. Data Visualizations

The project generates visualizations to communicate findings and operational performance.

| No. | Visualization | Purpose |
|---|---|---|
| 1 | Daily Demand | Analyze daily order trends |
| 2 | Monthly Demand | Understand seasonal demand patterns |
| 3 | Delivery Delay | Identify delivery inefficiencies |
| 4 | Regional Demand | Compare demand across states |
| 5 | Freight Cost | Analyze shipping cost distribution |
| 6 | Actual vs Predicted | Evaluate forecasting performance |
| 7 | Feature Importance | Understand influential features |
| 8 | Optimization Comparison | Compare demand and allocated capacity |
| 9 | Unmet Demand | Identify regional capacity shortages |

---

## 📁 Project Structure

```text
Week-6-Integrated-Logistics-Data-Science/
│
├── README.md
├── requirements.txt
│
├── data/
│   └── dataset_information.md
│
├── notebooks/
│   └── Week6_Logistics_Analysis.ipynb
│
├── src/
│   ├── data_cleaning.py
│   ├── eda.py
│   ├── demand_forecasting.py
│   └── optimization.py
│
├── outputs/
│   ├── cleaned_logistics_data.csv
│   ├── daily_demand.csv
│   ├── monthly_demand.csv
│   ├── model_results.csv
│   ├── model_comparison.csv
│   ├── forecast_results.csv
│   ├── optimization_results.csv
│   ├── regional_performance.csv
│   ├── feature_importance.csv
│   ├── final_project_summary.csv
│   │
│   └── visualizations/
│       ├── daily_demand.png
│       ├── monthly_demand.png
│       ├── delivery_delay.png
│       ├── regional_demand.png
│       ├── freight_cost.png
│       ├── actual_vs_predicted.png
│       ├── feature_importance.png
│       ├── optimization_comparison.png
│       └── unmet_demand.png
│
└── report/
    └── Week6_Final_Project_Report.docx
```

---

## 💻 Installation and Execution

### Step 1: Clone Repository

```bash
git clone https://github.com/YOUR-USERNAME/Week-6-Integrated-Logistics-Data-Science.git
```

### Step 2: Navigate to Project

```bash
cd Week-6-Integrated-Logistics-Data-Science
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download Dataset

Download the Olist dataset from Kaggle.

Extract the CSV files into the `data/` directory.

### Step 5: Execute Project

Open the Jupyter Notebook:

```bash
jupyter notebook
```

Run the notebook cells sequentially.

---

## 📦 Requirements

```text
numpy
pandas
matplotlib
seaborn
scikit-learn
scipy
openpyxl
python-docx
jupyter
```

---

## 💡 Business Recommendations

The project aims to support the following logistics improvement strategies:

1. Use demand forecasting to improve delivery capacity planning.
2. Allocate delivery resources according to regional demand.
3. Monitor regions with consistently high delivery delays.
4. Analyze freight costs to identify expensive delivery regions.
5. Identify regional capacity shortages before they affect operations.
6. Improve logistics planning through historical demand analysis.
7. Use predictive analytics to support operational decision-making.

Final recommendations should be based on the actual model and optimization outputs.

---

## ⚠️ Project Limitations

- The dataset contains historical e-commerce transactions rather than live logistics operations.
- The demand model forecasts overall daily order volume.
- Regional demand allocation assumes historical regional demand shares remain representative.
- Freight value is used as a proxy for regional delivery cost.
- Available delivery capacity is an illustrative assumption.
- The optimization model does not include actual vehicle GPS coordinates, road networks, or route distances.
- Model performance must be validated before real-world deployment.

---

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- End-to-End Data Science.
- Data Cleaning and Preprocessing.
- Exploratory Data Analysis.
- Feature Engineering.
- Machine Learning.
- Random Forest Regression.
- Time-Series Demand Forecasting.
- Model Evaluation.
- Linear Programming.
- Logistics Optimization.
- Statistical Analysis.
- Data Visualization.
- Business Decision-Making.

---

## 👨‍💻 Author

**Shreyas Rastogi**

Aspiring Data Scientist | Data Analytics | Machine Learning | Python | AI

---

## 📌 Project Information

**Assignment:** Week 6 – Integrated Data Science Project for Logistics Efficiency Improvement

**Domain:** Logistics and Supply Chain Analytics

**Project Type:** End-to-End Data Science

**Programming Language:** Python

**Dataset:** Brazilian E-Commerce Public Dataset by Olist

**Status:** Educational Project

---

⭐ If you find this project useful, feel free to explore the repository and share your feedback.
