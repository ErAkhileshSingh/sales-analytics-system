# 📊 Sales Analytics System

A comprehensive Python-based sales data analytics system that processes sales transactions, integrates with external APIs, performs data analysis, and generates business reports.

---

## 📁 Repository Structure

```
sales-analytics-system/
│
├── 📄 README.md                    # Project documentation
├── 📄 main.py                      # Main application entry point (Task 5.1)
├── 📄 requirements.txt             # Python dependencies
│
├── 📂 Q1_File_Handler/             # Part 1: File I/O & Preprocessing
│   ├── __init__.py
│   └── file_handler.py             # Task 1.1, 1.2, 1.3
│
├── 📂 Q2_Data_Processing/          # Part 2: Data Processing
│   ├── __init__.py
│   └── data_processor.py           # Task 2.1, 2.2, 2.3
│
├── 📂 Q3_API_Integration/          # Part 3: API Integration
│   ├── __init__.py
│   └── api_handler.py              # Task 3.1, 3.2
│
├── 📂 Q4_Report_Generation/        # Part 4: Report Generation
│   ├── __init__.py
│   └── report_generator.py         # Task 4.1
│
├── 📂 data/
│   ├── sales_data.txt              # Input sales data
│   └── enriched_sales_data.txt     # Generated enriched data
│
└── 📂 output/
    └── sales_report.txt            # Generated comprehensive report
```

---

## 🚀 How to Run

### Prerequisites
- Python 3.8+
- pip

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/sales-analytics-system.git
cd sales-analytics-system

# Install dependencies
pip install -r requirements.txt
```

### Run Main Application

```bash
python main.py
```

### Expected Console Output

```
==================================================
          SALES ANALYTICS SYSTEM
==================================================

[1/10] Reading sales data...
    ✓ Successfully read 80 lines

[2/10] Parsing and cleaning data...
    ✓ Parsed 80 records

[3/10] Filter Options Available:
    Regions: East, North, South, West
    Amount Range: ₹257.00 - ₹818,960.00

    Do you want to filter data? (y/n): n
    → No filters applied

[4/10] Validating transactions...
    ✓ Valid: 70 | Invalid: 10

[5/10] Analyzing sales data...
    ✓ Analysis complete

[6/10] Fetching product data from API...
    ✓ Fetched 100 products

[7/10] Enriching sales data...
    ✓ Enriched transactions

[8/10] Saving enriched data...
    ✓ Saved to: data/enriched_sales_data.txt

[9/10] Generating report...
    ✓ Report saved to: output/sales_report.txt

[10/10] Process Complete!
==================================================
```

---

## 📋 Assignment Tasks & Points

### Part 1: File Handling & Preprocessing (30 points)

| Task | Function | Description |
|------|----------|-------------|
| 1.1 | `read_sales_data()` | Read file with encoding handling |
| 1.2 | `parse_transactions()` | Parse and clean data, handle commas |
| 1.3 | `validate_and_filter()` | Validate rules, display filter options |

```bash
python Q1_File_Handler/file_handler.py
```

### Part 2: Data Processing (25 points)

| Task | Function | Description |
|------|----------|-------------|
| 2.1a | `calculate_total_revenue()` | Sum of all sales |
| 2.1b | `region_wise_sales()` | Sales analysis by region |
| 2.1c | `top_selling_products()` | Top n products by quantity |
| 2.1d | `customer_analysis()` | Customer purchase patterns |
| 2.2a | `daily_sales_trend()` | Daily revenue and customer count |
| 2.2b | `find_peak_sales_day()` | Highest revenue day |
| 2.3a | `low_performing_products()` | Products below threshold |

```bash
python Q2_Data_Processing/data_processor.py
```

### Part 3: API Integration (20 points)

| Task | Function | Description |
|------|----------|-------------|
| 3.1a | `fetch_all_products()` | Fetch from DummyJSON API |
| 3.1b | `create_product_mapping()` | Create ID → info mapping |
| 3.2 | `enrich_sales_data()` | Enrich with API data |
| - | `save_enriched_data()` | Save to pipe-delimited file |

```bash
python Q3_API_Integration/api_handler.py
```

### Part 4: Report Generation (15 points)

| Task | Function | Description |
|------|----------|-------------|
| 4.1 | `generate_sales_report()` | 8-section comprehensive report |

Report includes: Header, Overall Summary, Region-wise Performance, Top 5 Products, Top 5 Customers, Daily Sales Trend, Product Performance Analysis, API Enrichment Summary

```bash
python Q4_Report_Generation/report_generator.py
```

### Part 5: Main Application (10 points)

| Feature | Description |
|---------|-------------|
| Complete Workflow | 10-step execution flow |
| User Interaction | Filter options for region/amount |
| Error Handling | Try-except blocks throughout |

---

## 📁 Output Files Generated

| File | Description |
|------|-------------|
| `data/enriched_sales_data.txt` | Transactions enriched with API data |
| `output/sales_report.txt` | Comprehensive 8-section analysis report |

---

## 👨‍💻 Author

**[Your Name]**  
Module 3: Python Programming Assignment

---

## 📝 License

This project is created for educational purposes.
