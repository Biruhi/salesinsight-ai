# 📈 SalesInsight AI

🚀 **Live Demo**
https://salesinsight-ai-ho3ztgyemnd6ychxjsmpc6.streamlit.app/

SalesInsight AI is a Business Intelligence and Sales Analytics platform built with Python and Streamlit. It enables users to upload sales datasets, generate executive dashboards, analyze revenue and profitability trends, identify top-performing products and regions, and export business reports.

---

## 🚀 Features

### 📂 Data Upload

Supports:

* CSV Files
* Excel Files (XLSX)

Upload your sales dataset and instantly generate analytics dashboards.

---

### 📊 Executive Dashboard

Key performance indicators include:

* Total Revenue
* Total Profit
* Total Orders
* Average Order Value

---

### 📈 Revenue Analytics

Analyze business performance through:

* Revenue by Region
* Revenue Trends
* Revenue Distribution

---

### 🏆 Product Performance

Identify:

* Top Performing Products
* Product Revenue Contribution
* Product Sales Ranking

---

### 💰 Profit Analytics

Generate:

* Profit by Category
* Profitability Insights
* Margin Analysis

---

### 📤 Export Reports

Export analytics-ready datasets as:

* CSV
* Excel (XLSX)

---

## 📂 Sample Dataset

The repository includes sample datasets for testing:

* `sample_salesinsight_250.csv`
* `sample_salesinsight_250.xlsx`

These files contain 250 realistic sales records and can be uploaded directly into SalesInsight AI.

### Dataset Structure

```text
Date
Product
Category
Region
Revenue
Profit
Quantity
```

---

## 🛠 Technology Stack

* Python
* Streamlit
* Pandas
* Plotly
* OpenPyXL

---

## 📁 Project Structure

```text
salesinsight-ai/

├── app/
│   ├── analytics.py
│   ├── exporter.py
│   ├── loader.py
│   ├── logger.py
│   └── __init__.py
│
├── dashboard/
│   └── streamlit_app.py
│
├── sample_data/
│   ├── sample_salesinsight_250.csv
│   └── sample_salesinsight_250.xlsx
│
├── outputs/
│
├── requirements.txt
├── main.py
└── .gitignore
```

---

## ▶️ Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run dashboard/streamlit_app.py
```

---

## 📈 Key Capabilities

* Sales Analytics
* Revenue Tracking
* Profit Analysis
* Business Intelligence
* Dashboard Development
* Data Visualization
* Report Exporting

---

## 🎯 Business Use Cases

* Sales Performance Monitoring
* Revenue Reporting
* Regional Sales Analysis
* Product Performance Tracking
* Executive Business Dashboards

---

## 🔮 Future Enhancements

* Revenue Forecasting
* AI-Powered Insights
* Multi-file Upload Support
* Automated Reporting
* Database Integration
* User Authentication

---

## 👨‍💻 Author

**Biruhi Tesfaye Abeje**

Built as a portfolio project demonstrating:

* Python Development
* Streamlit Applications
* Data Analytics
* Business Intelligence
* Dashboard Design
* Reporting Automation
