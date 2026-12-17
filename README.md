# Superstore Sales Analysis

## 1. Project Overview

This project explores a Superstore sales dataset to identify business performance trends, evaluate product profitability, and understand customer and regional sales patterns.

The analysis uses Python to clean, process, analyse and visualise sales data, turning raw records into meaningful business insights that can support better decision-making.

## 2. Project Objectives

The main objectives were to:

- Examine overall sales and profit performance.
- Identify the highest-performing product categories.
- Evaluate profitability across product subcategories.
- Compare sales performance across regions.
- Identify the top 10 products and customers by sales.
- Analyse monthly and annual sales trends.
- Identify areas of potential business improvement.

## 3. Tools and Technologies

- **Python:** Data analysis and processing.
- **Pandas:** Data cleaning and manipulation.
- **Matplotlib:** Data visualisation.
- **VS Code:** Development environment.
- **CSV and Excel:** Data storage and handling.

## 4. Dataset Description

The dataset contains 10,194 records and 21 columns covering:

- Order information
- Customer details
- Product categories and subcategories
- Geographic information
- Sales, quantity, discount and profit

The dataset covers transactions from January 2023 to December 2026.

## 5. Data Cleaning and Preparation

The data preparation process involved:

- Inspecting the dataset structure and data types.
- Checking for missing values.
- Checking and removing duplicate records where necessary.
- Standardising text fields.
- Ensuring date columns were correctly formatted.
- Investigating an erroneous record with a missing Order ID.
- Preserving missing postal code values rather than inventing replacements.

The final working dataset contains 10,194 records.

## 6. Key Business Findings

### Overall Performance

| Metric | Result |
|---|---:|
| Total Records | 10,194 |
| Unique Orders | 5,111 |
| Unique Customers | 804 |
| Unique Products | 1,849 |
| Total Sales | 2,326,534.35 |
| Total Profit | 292,296.81 |
| Average Sales per Record | 228.23 |
| Average Profit per Record | 28.67 |

### Sales by Category

Technology generated the highest sales at 839,893.28, followed by Furniture at 754,747.76 and Office Supplies at 731,893.31.

### Profitability by Category

Technology contributed the highest profit, followed by Office Supplies. Furniture generated considerably lower profit despite its substantial sales.

### Regional Performance

The West region recorded the highest sales, followed by East, Central and South.

### Product Performance

The Canon imageCLASS 2200 Advanced Copier was the highest-selling product, generating 61,599.82 in sales.

### Customer Performance

Customer SM-20320 recorded the highest sales contribution among the customers analysed, with 25,043.05.

### Monthly and Annual Trends

Annual sales increased from 472,993.03 in 2024 to 613,933.58 in 2025 and 745,567.53 in 2026.

November 2026 recorded the highest monthly sales in the dataset at 118,454.51.

## 7. Areas Requiring Business Attention

The analysis identified several areas worth investigating:

- **Furniture profitability:** Furniture generated substantial sales but relatively low profit.
- **Tables:** This subcategory recorded the largest loss at -17,753.21.
- **Bookcases:** Recorded a loss of -3,632.07.
- **Supplies:** Recorded a loss of -1,171.39.
- **Regional performance:** The South region had the lowest sales and may require further investigation.

Potential contributing factors, such as discounts, pricing and operating costs, would need further analysis before recommending specific business changes.

## 8. Project Structure

```text
Superstore/
│
├── sample_-_superstore.xls
├── cleaned_superstore.csv
├── clean_data.py
├── analyze_superstore.py
├── README.md
│
└── analysis_outputs/
    ├── business_metrics.csv
    ├── sales_by_category.csv
    ├── profit_by_category.csv
    ├── sales_by_region.csv
    ├── profit_by_subcategory.csv
    ├── top_10_products.csv
    ├── top_10_customers.csv
    ├── monthly_sales.csv
    └── Charts/
```

## 9. Conclusion

The analysis demonstrates how data analytics can uncover patterns in sales performance, product profitability, customer contribution and regional trends.

Technology emerged as the strongest category in both sales and profit, while Furniture and the Tables subcategory presented profitability concerns.

The project provided practical experience in data cleaning, exploratory data analysis, aggregation, business interpretation and data visualisation using Python.

## 10. Author

**Data Analytics Portfolio Project**

Tools: Python | Pandas | Matplotlib | VS Code