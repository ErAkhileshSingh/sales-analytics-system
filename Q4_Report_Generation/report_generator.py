"""
Q4: Report Generation
=====================
Task 4.1: Generate Comprehensive Text Report

Creates a detailed sales analytics report with 8 sections:
1. Header
2. Overall Summary
3. Region-wise Performance
4. Top 5 Products
5. Top 5 Customers
6. Daily Sales Trend
7. Product Performance Analysis
8. API Enrichment Summary

Author: [Your Name]
Assignment: Module 3 - Python Programming
"""

import os
import sys
from datetime import datetime
from typing import List, Dict, Any, Tuple
from collections import defaultdict

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from Q1_File_Handler.file_handler import read_sales_data, parse_transactions, validate_and_filter
from Q2_Data_Processing.data_processor import (
    calculate_total_revenue,
    region_wise_sales,
    top_selling_products,
    customer_analysis,
    daily_sales_trend,
    find_peak_sales_day,
    low_performing_products
)


def format_currency(amount: float) -> str:
    """Format amount as Indian Rupees with commas."""
    # Format with Indian numbering system (lakhs, crores)
    if amount < 0:
        return f"-₹{abs(amount):,.2f}"
    return f"₹{amount:,.2f}"


def generate_sales_report(transactions: List[Dict[str, Any]], 
                          enriched_transactions: List[Dict[str, Any]] = None,
                          output_file: str = 'output/sales_report.txt') -> bool:
    """
    Generates a comprehensive formatted text report.
    
    Parameters:
    - transactions: list of validated transaction dictionaries
    - enriched_transactions: list of enriched transactions with API data (optional)
    - output_file: output file path (default: output/sales_report.txt)
    
    Returns: True if report generated successfully, False otherwise
    """
    if not transactions:
        print("✗ No transactions to generate report")
        return False
    
    # Get script directory for relative path resolution
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(script_dir)
    output_path = os.path.join(project_dir, output_file)
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            # ============================================================
            # SECTION 1: HEADER
            # ============================================================
            f.write("=" * 60 + "\n")
            f.write("              SALES ANALYTICS REPORT\n")
            f.write("=" * 60 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Records Processed: {len(transactions)}\n")
            f.write("=" * 60 + "\n\n")
            
            # ============================================================
            # SECTION 2: OVERALL SUMMARY
            # ============================================================
            total_revenue = calculate_total_revenue(transactions)
            total_transactions = len(transactions)
            avg_order_value = total_revenue / total_transactions if total_transactions > 0 else 0
            
            # Get date range
            dates = [t.get('Date', '') for t in transactions if t.get('Date')]
            date_range_start = min(dates) if dates else 'N/A'
            date_range_end = max(dates) if dates else 'N/A'
            
            f.write("OVERALL SUMMARY\n")
            f.write("-" * 60 + "\n")
            f.write(f"Total Revenue:        {format_currency(total_revenue)}\n")
            f.write(f"Total Transactions:   {total_transactions}\n")
            f.write(f"Average Order Value:  {format_currency(avg_order_value)}\n")
            f.write(f"Date Range:           {date_range_start} to {date_range_end}\n")
            f.write("\n")
            
            # ============================================================
            # SECTION 3: REGION-WISE PERFORMANCE
            # ============================================================
            regions = region_wise_sales(transactions)
            
            f.write("REGION-WISE PERFORMANCE\n")
            f.write("-" * 60 + "\n")
            f.write(f"{'Region':<12} {'Sales':>15} {'% of Total':>12} {'Transactions':>14}\n")
            f.write("-" * 60 + "\n")
            
            for region, stats in regions.items():
                f.write(f"{region:<12} {format_currency(stats['total_sales']):>15} "
                       f"{stats['percentage']:>10.2f}% {stats['transaction_count']:>14}\n")
            f.write("\n")
            
            # ============================================================
            # SECTION 4: TOP 5 PRODUCTS
            # ============================================================
            top_products = top_selling_products(transactions, n=5)
            
            f.write("TOP 5 PRODUCTS\n")
            f.write("-" * 60 + "\n")
            f.write(f"{'Rank':<6} {'Product Name':<25} {'Qty Sold':>10} {'Revenue':>15}\n")
            f.write("-" * 60 + "\n")
            
            for i, (name, qty, rev) in enumerate(top_products, 1):
                # Truncate product name if too long
                display_name = name[:22] + "..." if len(name) > 25 else name
                f.write(f"{i:<6} {display_name:<25} {qty:>10} {format_currency(rev):>15}\n")
            f.write("\n")
            
            # ============================================================
            # SECTION 5: TOP 5 CUSTOMERS
            # ============================================================
            customers = customer_analysis(transactions)
            top_customers = list(customers.items())[:5]
            
            f.write("TOP 5 CUSTOMERS\n")
            f.write("-" * 60 + "\n")
            f.write(f"{'Rank':<6} {'Customer ID':<15} {'Total Spent':>18} {'Order Count':>12}\n")
            f.write("-" * 60 + "\n")
            
            for i, (cust_id, stats) in enumerate(top_customers, 1):
                f.write(f"{i:<6} {cust_id:<15} {format_currency(stats['total_spent']):>18} "
                       f"{stats['purchase_count']:>12}\n")
            f.write("\n")
            
            # ============================================================
            # SECTION 6: DAILY SALES TREND
            # ============================================================
            daily_trends = daily_sales_trend(transactions)
            
            f.write("DAILY SALES TREND\n")
            f.write("-" * 60 + "\n")
            f.write(f"{'Date':<12} {'Revenue':>18} {'Transactions':>14} {'Unique Customers':>14}\n")
            f.write("-" * 60 + "\n")
            
            for date, stats in daily_trends.items():
                f.write(f"{date:<12} {format_currency(stats['revenue']):>18} "
                       f"{stats['transaction_count']:>14} {stats['unique_customers']:>14}\n")
            f.write("\n")
            
            # ============================================================
            # SECTION 7: PRODUCT PERFORMANCE ANALYSIS
            # ============================================================
            peak_day = find_peak_sales_day(transactions)
            low_products = low_performing_products(transactions, threshold=10)
            
            f.write("PRODUCT PERFORMANCE ANALYSIS\n")
            f.write("-" * 60 + "\n")
            
            # Best selling day
            f.write(f"Best Selling Day: {peak_day[0]}\n")
            f.write(f"  - Revenue: {format_currency(peak_day[1])}\n")
            f.write(f"  - Transactions: {peak_day[2]}\n")
            f.write("\n")
            
            # Low performing products
            f.write("Low Performing Products (Quantity < 10):\n")
            if low_products:
                for name, qty, rev in low_products[:5]:  # Show top 5 low performers
                    f.write(f"  - {name}: {qty} units, {format_currency(rev)}\n")
            else:
                f.write("  - None identified\n")
            f.write("\n")
            
            # Average transaction value per region
            f.write("Average Transaction Value by Region:\n")
            for region, stats in regions.items():
                if stats['transaction_count'] > 0:
                    avg_trans = stats['total_sales'] / stats['transaction_count']
                    f.write(f"  - {region}: {format_currency(avg_trans)}\n")
            f.write("\n")
            
            # ============================================================
            # SECTION 8: API ENRICHMENT SUMMARY
            # ============================================================
            f.write("API ENRICHMENT SUMMARY\n")
            f.write("-" * 60 + "\n")
            
            if enriched_transactions:
                total_enriched = len(enriched_transactions)
                matched = sum(1 for t in enriched_transactions if t.get('API_Match', False))
                unmatched = total_enriched - matched
                success_rate = (matched / total_enriched * 100) if total_enriched > 0 else 0
                
                f.write(f"Total Products Processed:     {total_enriched}\n")
                f.write(f"Successfully Enriched:        {matched}\n")
                f.write(f"Success Rate:                 {success_rate:.2f}%\n")
                f.write("\n")
                
                # List products that couldn't be enriched
                f.write("Products That Couldn't Be Enriched:\n")
                unenriched_products = set()
                for t in enriched_transactions:
                    if not t.get('API_Match', False):
                        unenriched_products.add(f"{t.get('ProductID', 'Unknown')} - {t.get('ProductName', 'Unknown')}")
                
                if unenriched_products:
                    for product in sorted(unenriched_products)[:10]:  # Show max 10
                        f.write(f"  - {product}\n")
                else:
                    f.write("  - All products successfully enriched\n")
            else:
                f.write("No enriched data available.\n")
                f.write("Run API enrichment to populate this section.\n")
            
            f.write("\n")
            f.write("=" * 60 + "\n")
            f.write("              END OF REPORT\n")
            f.write("=" * 60 + "\n")
        
        print(f"✓ Report generated successfully: {output_path}")
        return True
        
    except IOError as e:
        print(f"✗ Error writing report: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False


# ============================================================
# DEMONSTRATION / TEST
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("    Q4: REPORT GENERATION - DEMONSTRATION")
    print("=" * 70)
    
    # Load data using Q1 functions
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_file = os.path.join(script_dir, '..', 'data', 'sales_data.txt')
    
    print("\n" + "-" * 70)
    print("Loading and validating data...")
    print("-" * 70)
    
    raw_lines = read_sales_data(data_file)
    transactions = parse_transactions(raw_lines)
    valid_trans, _, _ = validate_and_filter(transactions)
    
    print(f"  Loaded {len(valid_trans)} valid transactions")
    
    # Try to load enriched data if available
    enriched_file = os.path.join(script_dir, '..', 'data', 'enriched_sales_data.txt')
    enriched_trans = None
    
    if os.path.exists(enriched_file):
        print(f"  Loading enriched data from: {enriched_file}")
        enriched_lines = read_sales_data(enriched_file)
        enriched_trans = parse_transactions(enriched_lines)
        print(f"  Loaded {len(enriched_trans)} enriched transactions")
    else:
        print("  No enriched data file found - enrichment section will be empty")
    
    # Generate Report
    print("\n" + "-" * 70)
    print("Task 4.1: Generating Comprehensive Sales Report")
    print("-" * 70)
    
    success = generate_sales_report(valid_trans, enriched_trans)
    
    if success:
        print("\n" + "-" * 70)
        print("Report Preview (first 50 lines):")
        print("-" * 70)
        
        report_path = os.path.join(script_dir, '..', 'output', 'sales_report.txt')
        with open(report_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()[:50]
            for line in lines:
                print(line.rstrip())
    
    print("\n" + "=" * 70)
    print("    Q4 COMPLETED SUCCESSFULLY!")
    print("=" * 70)
