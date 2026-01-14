"""
Q2: Data Processing
===================
Task 2.1: Sales Summary Calculator
Task 2.2: Date-based Analysis
Task 2.3: Product Performance

Author: [Your Name]
Assignment: Module 3 - Python Programming
"""

import os
import sys
from typing import List, Dict, Tuple, Any
from collections import defaultdict

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from Q1_File_Handler.file_handler import read_sales_data, parse_transactions, validate_and_filter


# ============================================================
# TASK 2.1a: Calculate Total Revenue (3 points)
# ============================================================

def calculate_total_revenue(transactions: List[Dict]) -> float:
    """
    Calculates total revenue from all transactions.
    
    Args:
        transactions: list of transaction dictionaries
        
    Returns: 
        float (total revenue)
        
    Expected Output: 
        Single number representing sum of (Quantity * UnitPrice)
        Example: 1545000.50
        
    Evaluation:
        ✓ Returns exact correct total (3 points)
    """
    total = 0.0
    for trans in transactions:
        quantity = trans.get('Quantity', 0)
        unit_price = trans.get('UnitPrice', 0)
        total += quantity * unit_price
    return total


# ============================================================
# TASK 2.1b: Region-wise Sales Analysis (4 points)
# ============================================================

def region_wise_sales(transactions: List[Dict]) -> Dict[str, Dict[str, Any]]:
    """
    Analyzes sales by region.
    
    Args:
        transactions: list of transaction dictionaries
        
    Returns: 
        dictionary with region statistics
        
    Expected Output Format:
        {
            'North': {
                'total_sales': 450000.0,
                'transaction_count': 15,
                'percentage': 29.13
            },
            'South': {...},
            ...
        }
        
    Requirements:
        - Calculate total sales per region
        - Count transactions per region
        - Calculate percentage of total sales
        - Sort by total_sales in descending order
        
    Evaluation:
        ✓ Correct totals per region (2 points)
        ✓ Correct transaction counts (1 point)
        ✓ Correct percentage calculations (1 point)
    """
    # Calculate totals per region
    region_data = defaultdict(lambda: {'total_sales': 0.0, 'transaction_count': 0})
    
    for trans in transactions:
        region = trans.get('Region', 'Unknown')
        amount = trans.get('Quantity', 0) * trans.get('UnitPrice', 0)
        region_data[region]['total_sales'] += amount
        region_data[region]['transaction_count'] += 1
    
    # Calculate grand total for percentage
    grand_total = sum(r['total_sales'] for r in region_data.values())
    
    # Add percentage
    for region in region_data:
        if grand_total > 0:
            percentage = (region_data[region]['total_sales'] / grand_total) * 100
            region_data[region]['percentage'] = round(percentage, 2)
        else:
            region_data[region]['percentage'] = 0.0
    
    # Sort by total_sales descending
    sorted_regions = dict(
        sorted(region_data.items(), key=lambda x: x[1]['total_sales'], reverse=True)
    )
    
    return sorted_regions


# ============================================================
# TASK 2.1c: Top Selling Products (4 points)
# ============================================================

def top_selling_products(transactions: List[Dict], n: int = 5) -> List[Tuple[str, int, float]]:
    """
    Finds top n products by total quantity sold.
    
    Args:
        transactions: list of transaction dictionaries
        n: number of top products to return (default 5)
        
    Returns: 
        list of tuples
        
    Expected Output Format:
        [
            ('Laptop', 45, 2250000.0),   # (ProductName, TotalQuantity, TotalRevenue)
            ('Mouse', 38, 19000.0),
            ...
        ]
        
    Requirements:
        - Aggregate by ProductName
        - Calculate total quantity sold
        - Calculate total revenue for each product
        - Sort by TotalQuantity descending
        - Return top n products
        
    Evaluation:
        ✓ Correct aggregation (2 points)
        ✓ Correct sorting (1 point)
        ✓ Returns top n items (1 point)
    """
    product_data = defaultdict(lambda: {'quantity': 0, 'revenue': 0.0})
    
    for trans in transactions:
        product_name = trans.get('ProductName', 'Unknown')
        quantity = trans.get('Quantity', 0)
        unit_price = trans.get('UnitPrice', 0)
        
        product_data[product_name]['quantity'] += quantity
        product_data[product_name]['revenue'] += quantity * unit_price
    
    # Convert to list of tuples
    products_list = [
        (name, data['quantity'], data['revenue'])
        for name, data in product_data.items()
    ]
    
    # Sort by TotalQuantity descending
    products_list.sort(key=lambda x: x[1], reverse=True)
    
    # Return top n
    return products_list[:n]


# ============================================================
# TASK 2.1d: Customer Purchase Analysis (5 points)
# ============================================================

def customer_analysis(transactions: List[Dict]) -> Dict[str, Dict[str, Any]]:
    """
    Analyzes customer purchase patterns.
    
    Args:
        transactions: list of transaction dictionaries
        
    Returns: 
        dictionary of customer statistics
        
    Expected Output Format:
        {
            'C001': {
                'total_spent': 95000.0,
                'purchase_count': 3,
                'avg_order_value': 31666.67,
                'products_bought': ['Laptop', 'Mouse', 'Keyboard']
            },
            'C002': {...},
            ...
        }
        
    Requirements:
        - Calculate total amount spent per customer
        - Count number of purchases
        - Calculate average order value
        - List unique products bought
        - Sort by total_spent descending
        
    Evaluation:
        ✓ All metrics calculated correctly (3 points)
        ✓ Products list is unique (1 point)
        ✓ Sorted correctly (1 point)
    """
    customer_data = defaultdict(lambda: {
        'total_spent': 0.0,
        'purchase_count': 0,
        'products': set()
    })
    
    for trans in transactions:
        customer_id = trans.get('CustomerID', 'Unknown')
        amount = trans.get('Quantity', 0) * trans.get('UnitPrice', 0)
        product_name = trans.get('ProductName', 'Unknown')
        
        customer_data[customer_id]['total_spent'] += amount
        customer_data[customer_id]['purchase_count'] += 1
        customer_data[customer_id]['products'].add(product_name)
    
    # Convert to final format
    result = {}
    for customer_id, data in customer_data.items():
        avg_order = data['total_spent'] / data['purchase_count'] if data['purchase_count'] > 0 else 0
        result[customer_id] = {
            'total_spent': round(data['total_spent'], 2),
            'purchase_count': data['purchase_count'],
            'avg_order_value': round(avg_order, 2),
            'products_bought': sorted(list(data['products']))  # Unique products
        }
    
    # Sort by total_spent descending
    sorted_result = dict(
        sorted(result.items(), key=lambda x: x[1]['total_spent'], reverse=True)
    )
    
    return sorted_result


# ============================================================
# TASK 2.2a: Daily Sales Trend (4 points)
# ============================================================

def daily_sales_trend(transactions: List[Dict]) -> Dict[str, Dict[str, Any]]:
    """
    Analyzes sales trends by date.
    
    Args:
        transactions: list of transaction dictionaries
        
    Returns: 
        dictionary sorted by date
        
    Expected Output Format:
        {
            '2024-12-01': {
                'revenue': 125000.0,
                'transaction_count': 8,
                'unique_customers': 6
            },
            '2024-12-02': {...},
            ...
        }
        
    Requirements:
        - Group by date
        - Calculate daily revenue
        - Count daily transactions
        - Count unique customers per day
        - Sort chronologically
        
    Evaluation:
        ✓ All three metrics correct for each date (4 points)
    """
    date_data = defaultdict(lambda: {
        'revenue': 0.0,
        'transaction_count': 0,
        'customers': set()
    })
    
    for trans in transactions:
        date = trans.get('Date', 'Unknown')
        amount = trans.get('Quantity', 0) * trans.get('UnitPrice', 0)
        customer_id = trans.get('CustomerID', 'Unknown')
        
        date_data[date]['revenue'] += amount
        date_data[date]['transaction_count'] += 1
        date_data[date]['customers'].add(customer_id)
    
    # Convert to final format and sort chronologically
    result = {}
    for date in sorted(date_data.keys()):
        data = date_data[date]
        result[date] = {
            'revenue': round(data['revenue'], 2),
            'transaction_count': data['transaction_count'],
            'unique_customers': len(data['customers'])
        }
    
    return result


# ============================================================
# TASK 2.2b: Find Peak Sales Day (3 points)
# ============================================================

def find_peak_sales_day(transactions: List[Dict]) -> Tuple[str, float, int]:
    """
    Identifies the date with highest revenue.
    
    Args:
        transactions: list of transaction dictionaries
        
    Returns: 
        tuple (date, revenue, transaction_count)
        
    Expected Output Format:
        ('2024-12-15', 185000.0, 12)
        
    Evaluation:
        ✓ Returns correct date with metrics (3 points)
    """
    daily_data = daily_sales_trend(transactions)
    
    if not daily_data:
        return ('', 0.0, 0)
    
    # Find the date with highest revenue
    peak_date = max(daily_data.keys(), key=lambda d: daily_data[d]['revenue'])
    peak_stats = daily_data[peak_date]
    
    return (peak_date, peak_stats['revenue'], peak_stats['transaction_count'])


# ============================================================
# TASK 2.3a: Low Performing Products (2 points)
# ============================================================

def low_performing_products(transactions: List[Dict], threshold: int = 10) -> List[Tuple[str, int, float]]:
    """
    Identifies products with low sales.
    
    Args:
        transactions: list of transaction dictionaries
        threshold: quantity threshold (default 10)
        
    Returns: 
        list of tuples
        
    Expected Output Format:
        [
            ('Webcam', 4, 12000.0),     # (ProductName, TotalQuantity, TotalRevenue)
            ('Headphones', 7, 10500.0),
            ...
        ]
        
    Requirements:
        - Find products with total quantity < threshold
        - Include total quantity and revenue
        - Sort by TotalQuantity ascending
        
    Evaluation:
        ✓ Correct identification and sorting (2 points)
    """
    product_data = defaultdict(lambda: {'quantity': 0, 'revenue': 0.0})
    
    for trans in transactions:
        product_name = trans.get('ProductName', 'Unknown')
        quantity = trans.get('Quantity', 0)
        unit_price = trans.get('UnitPrice', 0)
        
        product_data[product_name]['quantity'] += quantity
        product_data[product_name]['revenue'] += quantity * unit_price
    
    # Filter products with quantity < threshold
    low_performers = [
        (name, data['quantity'], data['revenue'])
        for name, data in product_data.items()
        if data['quantity'] < threshold
    ]
    
    # Sort by TotalQuantity ascending
    low_performers.sort(key=lambda x: x[1])
    
    return low_performers


# ============================================================
# DEMONSTRATION / TEST
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("    Q2: DATA PROCESSING - DEMONSTRATION")
    print("=" * 70)
    
    # Load data using Q1 functions
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_file = os.path.join(script_dir, '..', 'data', 'sales_data.txt')
    
    raw_lines = read_sales_data(data_file)
    transactions = parse_transactions(raw_lines)
    valid_trans, _, _ = validate_and_filter(transactions)
    
    # Task 2.1a
    print("\n" + "-" * 70)
    print("TASK 2.1a: calculate_total_revenue()")
    print("-" * 70)
    revenue = calculate_total_revenue(valid_trans)
    print(f"✓ Total Revenue: {revenue:,.2f}")
    
    # Task 2.1b
    print("\n" + "-" * 70)
    print("TASK 2.1b: region_wise_sales()")
    print("-" * 70)
    regions = region_wise_sales(valid_trans)
    for region, stats in regions.items():
        print(f"  {region}: {stats['total_sales']:>15,.2f} ({stats['percentage']:>5.2f}%) - {stats['transaction_count']} transactions")
    
    # Task 2.1c
    print("\n" + "-" * 70)
    print("TASK 2.1c: top_selling_products(n=5)")
    print("-" * 70)
    for name, qty, rev in top_selling_products(valid_trans, 5):
        print(f"  {name:<25} Qty: {qty:>4}  Revenue: {rev:>12,.2f}")
    
    # Task 2.1d
    print("\n" + "-" * 70)
    print("TASK 2.1d: customer_analysis() - Top 5")
    print("-" * 70)
    for cust_id, stats in list(customer_analysis(valid_trans).items())[:5]:
        print(f"  {cust_id}: Spent {stats['total_spent']:>12,.2f}, {stats['purchase_count']} orders")
    
    # Task 2.2a
    print("\n" + "-" * 70)
    print("TASK 2.2a: daily_sales_trend() - First 5 days")
    print("-" * 70)
    for date, stats in list(daily_sales_trend(valid_trans).items())[:5]:
        print(f"  {date}: Revenue {stats['revenue']:>12,.2f}, {stats['unique_customers']} customers")
    
    # Task 2.2b
    print("\n" + "-" * 70)
    print("TASK 2.2b: find_peak_sales_day()")
    print("-" * 70)
    peak = find_peak_sales_day(valid_trans)
    print(f"  Peak Day: {peak[0]} | Revenue: {peak[1]:,.2f} | Transactions: {peak[2]}")
    
    # Task 2.3a
    print("\n" + "-" * 70)
    print("TASK 2.3a: low_performing_products(threshold=10)")
    print("-" * 70)
    for name, qty, rev in low_performing_products(valid_trans):
        print(f"  {name:<25} Qty: {qty:>4}")
    
    print("\n" + "=" * 70)
    print("    Q2 COMPLETED SUCCESSFULLY!")
    print("=" * 70)
