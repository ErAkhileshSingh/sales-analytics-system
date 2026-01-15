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
git clone https://github.com/ErAkhileshSingh/sales-analytics-system.git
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

## 📋 Project Modules

### File Handling (`utils/file_handler.py`)
Responsible for reading the raw pipe-delimited text files.
- `read_sales_data`: Loads the file, handling weird encodings.
- `parse_transactions`: Cleans up the data (fixing commas in numbers, etc).
- `validate_and_filter`: Checks for bad records (missing IDs, negative prices) so we only process good data.

### Data Processing (`utils/data_processor.py`)
The heavy lifting for analytics.
- **Revenue**: Calculates total sales and averages.
- **Regions**: Breakdows sales by North/South/East/West.
- **Products**: Finds top sellers and low performers.
- **Trends**: Analyzes daily sales to find peak days.

### API & Reports (`utils/api_handler.py`)
- **API**: Connects to the DummyJSON API to fetch extra product details (matching IDs like P101 -> 1).
- **Enrichment**: Adds brand/category info to our sales data.
- **Reporting**: Generates the final 8-section textual report.

---

## 📁 Output Files Generated

| File | Description |
|------|-------------|
| `data/enriched_sales_data.txt` | Transactions enriched with API data |
| `output/sales_report.txt` | Comprehensive 8-section analysis report |

---

## 👨‍💻 Author

**Akhilesh Singh**  
Module 3: Python Programming Assignment

