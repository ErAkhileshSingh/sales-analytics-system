"""
Sales Analytics System - Main Application
==========================================
Task 5.1: Main Script with Complete Execution Flow

A comprehensive Python system for processing, analyzing, and reporting 
on sales transaction data.

Author: [Your Name]
Assignment: Module 3 - Python Programming
"""

import os
import sys
import io
from datetime import datetime

# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import from Q1: File Handler
from Q1_File_Handler.file_handler import (
    read_sales_data,
    parse_transactions,
    validate_and_filter
)

# Import from Q2: Data Processing
from Q2_Data_Processing.data_processor import (
    calculate_total_revenue,
    region_wise_sales,
    top_selling_products,
    customer_analysis,
    daily_sales_trend,
    find_peak_sales_day,
    low_performing_products
)

# Import from Q3: API Integration
from Q3_API_Integration.api_handler import (
    fetch_all_products,
    create_product_mapping,
    enrich_sales_data,
    save_enriched_data
)

# Import from Q4: Report Generation
from Q4_Report_Generation.report_generator import generate_sales_report


def format_currency(amount: float) -> str:
    """Format amount as Indian Rupees with commas."""
    return f"₹{amount:,.2f}"


def display_welcome():
    """Print welcome message."""
    print("\n" + "=" * 50)
    print("          SALES ANALYTICS SYSTEM")
    print("=" * 50)
    print()


def get_filter_options(transactions: list) -> dict:
    """
    Display available filter options to user.
    
    Returns dict with available regions and amount range.
    """
    # Get unique regions
    regions = set()
    min_amount = float('inf')
    max_amount = float('-inf')
    
    for t in transactions:
        region = t.get('Region', '')
        if region:
            regions.add(region)
        
        amount = t.get('Quantity', 0) * t.get('UnitPrice', 0)
        if amount > 0:
            min_amount = min(min_amount, amount)
            max_amount = max(max_amount, amount)
    
    return {
        'regions': sorted(list(regions)),
        'min_amount': min_amount if min_amount != float('inf') else 0,
        'max_amount': max_amount if max_amount != float('-inf') else 0
    }


def apply_filters(transactions: list) -> list:
    """
    Apply user-selected filters to transactions.
    
    Returns filtered list of transactions.
    """
    options = get_filter_options(transactions)
    
    print(f"    Regions: {', '.join(options['regions'])}")
    print(f"    Amount Range: {format_currency(options['min_amount'])} - {format_currency(options['max_amount'])}")
    print()
    
    try:
        choice = input("    Do you want to filter data? (y/n): ").strip().lower()
    except EOFError:
        choice = 'n'
    
    if choice != 'y':
        print("    → No filters applied")
        return transactions
    
    filtered = transactions.copy()
    
    # Ask for region filter
    try:
        region_input = input(f"    Enter region to filter (or press Enter to skip): ").strip()
    except EOFError:
        region_input = ''
    
    if region_input:
        filtered = [t for t in filtered if t.get('Region', '').lower() == region_input.lower()]
        print(f"    → Filtered by region: {region_input}")
    
    # Ask for amount filter
    try:
        min_input = input("    Enter minimum amount (or press Enter to skip): ").strip()
    except EOFError:
        min_input = ''
    
    if min_input:
        try:
            min_val = float(min_input.replace(',', '').replace('₹', ''))
            filtered = [t for t in filtered 
                       if (t.get('Quantity', 0) * t.get('UnitPrice', 0)) >= min_val]
            print(f"    → Filtered by min amount: {format_currency(min_val)}")
        except ValueError:
            print("    → Invalid amount, skipping...")
    
    print(f"    → {len(filtered)} transactions after filtering")
    return filtered


def main():
    """
    Main execution function.
    
    Workflow:
    1. Print welcome message
    2. Read sales data file (handle encoding)
    3. Parse and clean transactions
    4. Display filter options and apply if requested
    5. Validate transactions
    6. Display validation summary
    7. Perform all data analyses
    8. Fetch products from API
    9. Enrich sales data with API info
    10. Save enriched data to file
    11. Generate comprehensive report
    12. Print success message with file locations
    """
    
    try:
        # ============================================================
        # STEP 0: Welcome
        # ============================================================
        display_welcome()
        
        # Define paths
        script_dir = os.path.dirname(os.path.abspath(__file__))
        data_file = os.path.join(script_dir, "data", "sales_data.txt")
        
        # ============================================================
        # STEP 1: Read Sales Data
        # ============================================================
        print("[1/10] Reading sales data...")
        try:
            raw_lines = read_sales_data(data_file)
            print(f"    ✓ Successfully read {len(raw_lines)} lines")
        except FileNotFoundError:
            print(f"    ✗ File not found: {data_file}")
            return
        except Exception as e:
            print(f"    ✗ Error reading file: {e}")
            return
        
        # ============================================================
        # STEP 2: Parse and Clean Data
        # ============================================================
        print("\n[2/10] Parsing and cleaning data...")
        transactions = parse_transactions(raw_lines)
        print(f"    ✓ Parsed {len(transactions)} records")
        
        # ============================================================
        # STEP 3: Filter Options
        # ============================================================
        print("\n[3/10] Filter Options Available:")
        filtered_transactions = apply_filters(transactions)
        
        # ============================================================
        # STEP 4: Validate Transactions
        # ============================================================
        print("\n[4/10] Validating transactions...")
        valid_trans, invalid_count, error_log = validate_and_filter(filtered_transactions)
        print(f"    ✓ Valid: {len(valid_trans)} | Invalid: {invalid_count}")
        
        if not valid_trans:
            print("    ✗ No valid transactions to process!")
            return
        
        # ============================================================
        # STEP 5: Analyze Sales Data
        # ============================================================
        print("\n[5/10] Analyzing sales data...")
        
        # Run all analysis functions
        total_revenue = calculate_total_revenue(valid_trans)
        regions = region_wise_sales(valid_trans)
        top_products = top_selling_products(valid_trans, n=5)
        customers = customer_analysis(valid_trans)
        daily_trends = daily_sales_trend(valid_trans)
        peak_day = find_peak_sales_day(valid_trans)
        low_products = low_performing_products(valid_trans, threshold=10)
        
        print(f"    ✓ Analysis complete")
        print(f"      - Total Revenue: {format_currency(total_revenue)}")
        print(f"      - Regions Analyzed: {len(regions)}")
        print(f"      - Peak Day: {peak_day[0]} ({format_currency(peak_day[1])})")
        
        # ============================================================
        # STEP 6: Fetch Products from API
        # ============================================================
        print("\n[6/10] Fetching product data from API...")
        try:
            api_products = fetch_all_products()
            if api_products:
                print(f"    ✓ Fetched {len(api_products)} products")
            else:
                print("    ⚠ Could not fetch products from API")
                api_products = []
        except Exception as e:
            print(f"    ⚠ API error: {e}")
            api_products = []
        
        # ============================================================
        # STEP 7: Enrich Sales Data
        # ============================================================
        print("\n[7/10] Enriching sales data...")
        if api_products:
            product_mapping = create_product_mapping(api_products)
            enriched_trans = enrich_sales_data(valid_trans, product_mapping)
            
            # Calculate success rate
            matched = sum(1 for t in enriched_trans if t.get('API_Match', False))
            success_rate = (matched / len(enriched_trans) * 100) if enriched_trans else 0
            print(f"    ✓ Enriched {matched}/{len(enriched_trans)} transactions ({success_rate:.1f}%)")
        else:
            enriched_trans = valid_trans
            print("    → Skipped (no API data available)")
        
        # ============================================================
        # STEP 8: Save Enriched Data
        # ============================================================
        print("\n[8/10] Saving enriched data...")
        enriched_file = os.path.join(script_dir, "data", "enriched_sales_data.txt")
        
        if api_products and enriched_trans:
            if save_enriched_data(enriched_trans, 'data/enriched_sales_data.txt'):
                print(f"    ✓ Saved to: data/enriched_sales_data.txt")
            else:
                print("    ⚠ Could not save enriched data")
        else:
            print("    → Skipped (no enriched data to save)")
        
        # ============================================================
        # STEP 9: Generate Report
        # ============================================================
        print("\n[9/10] Generating report...")
        
        # Use enriched transactions for report if available
        report_enriched = enriched_trans if api_products else None
        
        if generate_sales_report(valid_trans, report_enriched, 'output/sales_report.txt'):
            print(f"    ✓ Report saved to: output/sales_report.txt")
        else:
            print("    ⚠ Could not generate report")
        
        # ============================================================
        # STEP 10: Complete
        # ============================================================
        print("\n[10/10] Process Complete!")
        print("=" * 50)
        
        # Print summary
        print("\n📊 SUMMARY:")
        print(f"    • Total Revenue:      {format_currency(total_revenue)}")
        print(f"    • Transactions:       {len(valid_trans)}")
        
        # Get top region safely
        top_region = list(regions.keys())[0] if regions else "N/A"
        top_region_pct = regions[top_region]['percentage'] if regions else 0
        print(f"    • Top Region:         {top_region} ({top_region_pct:.1f}%)")
        
        # Get top product safely (tuple: name, quantity, revenue)
        if top_products:
            top_prod_name, top_prod_qty, top_prod_rev = top_products[0]
            print(f"    • Top Product:        {top_prod_name} ({top_prod_qty} units)")
        
        # Get top customer safely
        if customers:
            top_cust_id = list(customers.keys())[0]
            top_cust_spent = customers[top_cust_id]['total_spent']
            print(f"    • Top Customer:       {top_cust_id} ({format_currency(top_cust_spent)})")
        
        print("\n📁 OUTPUT FILES:")
        print("    1. data/enriched_sales_data.txt  - Enriched transaction data")
        print("    2. output/sales_report.txt       - Comprehensive analysis report")
        
        print("\n" + "=" * 50)
        print("         Thank you for using Sales Analytics!")
        print("=" * 50 + "\n")
        
    except KeyboardInterrupt:
        print("\n\n    ⚠ Process interrupted by user")
    except Exception as e:
        print(f"\n    ✗ Unexpected error: {e}")
        print("    Please check your data and try again.")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
