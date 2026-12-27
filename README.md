# Telecom Customer Churn Analysis

A Python exploratory data analysis project using the IBM Telco Customer Churn dataset. The project examines customer churn patterns across demographics, subscribed services, contract types, payment methods, and customer tenure.

## Project objective

The goal is to identify customer segments with higher churn rates and understand how customer characteristics and service choices relate to churn. These findings can help a business investigate retention risks and plan further analysis.

## Tools and technologies

- Python
- Pandas
- Matplotlib
- Excel dataset (`.xlsx`)

## Repository structure

```text
Telecom-Customer-Churn-Analysis/
├── data/
│   └── telco_customer_churn.xlsx
├── outputs/
│   └── (charts generated when the script runs)
├── telecom_churn_analysis.py
├── requirements.txt
└── README.md
```

## Dataset

The repository includes the Excel dataset supplied for this project:

`data/telco_customer_churn.xlsx`

It contains 7,043 customer records and 21 columns, including customer demographics, services, contract details, charges, tenure, and churn status.

If you redistribute this repository, make sure you comply with the dataset provider's applicable terms and attribution requirements.

## Setup and run

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Telecom-Customer-Churn-Analysis.git
cd Telecom-Customer-Churn-Analysis
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the analysis

```bash
python telecom_churn_analysis.py
```

The script reads the included Excel file, prints the analysis in the terminal, and saves charts in the `outputs/` directory.

You can also provide a different Excel or CSV file:

```bash
python telecom_churn_analysis.py --data "path/to/dataset.xlsx"
```

## Analysis performed

- Dataset overview and descriptive statistics
- Data types, missing values, and duplicate checks
- Overall churn count and overall churn rate
- Churn counts and churn rates by customer demographics
- Churn rates by phone, internet, security, backup, and support services
- Churn rates by contract type and payment method
- Churn rate by customer tenure groups
- Matplotlib visualizations for selected customer segments

## Methodology note

The analysis calculates churn rate within each segment:

`Churn Rate (%) = (Churned Customers in Segment / Total Customers in Segment) × 100`

This supports fairer comparisons between segments of different sizes than comparing churn counts alone.

## Author

Pooja Foujdar
GitHub: https://github.com/poojafoujdar640-pixel