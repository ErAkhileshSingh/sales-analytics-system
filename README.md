# 📊 Sales Analytics System

A comprehensive Python-based sales data analytics system that processes sales transactions, integrates with external APIs, performs data analysis, and generates business reports.

---

## 📁 Repository Structure

```
sales-analytics-system/
│
├── 📄 README.md                    # Project documentation
├── 📄 main.py                      # Main application entry point
├── 📄 requirements.txt             # Python dependencies
│
├── 📂 utils/                       # Utility packages per functionality
│   ├── file_handler.py             # Part 1: File I/O & Preprocessing
│   ├── data_processor.py           # Part 2: Data Analysis
│   └── api_handler.py              # Parts 3 & 4: API Integration + Reports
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

## 📋 Module Descriptions

### Part 1: File Handling (`utils/file_handler.py`)

Handles all file reading, parsing, validation, and filtering.
- **read_sales_data**: Robust file reading with encoding handling.
- **parse_transactions**: Cleaning and parsing raw data into dictionaries.
- **validate_and_filter**: Data validation rules and filtering logic.

### Part 2: Data Processing (`utils/data_processor.py`)

Contains all analytical functions.
- **calculate_total_revenue**: Overall sales calculation.
- **region_wise_sales**: Geographic analysis.
- **top_selling_products**: Product ranking.
- **customer_analysis**: Customer spending insights.
- **daily_sales_trend**: Time-series analysis.

### Parts 3 & 4: API & Reports (`utils/api_handler.py`)

Handles external integrations and report generation.
- **APIHandler**: Class for managing DummyJSON API interactions.
- **enrich_sales_data**: Integrating API data with local sales records.
- **generate_sales_report**: Creating the final 8-section comprehensive report.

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
