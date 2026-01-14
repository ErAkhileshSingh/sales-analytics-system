"""
Data Processor Module
Handles data cleaning, validation, and analysis of sales records.

Part 2: Data Processing (Lists, Dictionaries & Functions)
"""

from typing import List, Dict, Tuple, Any
from collections import defaultdict


# ================================================================
# Task 2.1a: Calculate Total Revenue
# ================================================================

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
    """
    total = 0.0
    for trans in transactions:
        quantity = trans.get('Quantity', 0)
        unit_price = trans.get('UnitPrice', 0)
        total += quantity * unit_price
    return total


# ================================================================
# Task 2.1b: Region-wise Sales Analysis
# ================================================================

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
    
    # Sort by total_sales descending and convert to regular dict
    sorted_regions = dict(
        sorted(region_data.items(), key=lambda x: x[1]['total_sales'], reverse=True)
    )
    
    return sorted_regions


# ================================================================
# Task 2.1c: Top Selling Products
# ================================================================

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
    """
    product_data = defaultdict(lambda: {'quantity': 0, 'revenue': 0.0})
    
    for trans in transactions:
        product_name = trans.get('ProductName', 'Unknown')
        quantity = trans.get('Quantity', 0)
        unit_price = trans.get('UnitPrice', 0)
        
        product_data[product_name]['quantity'] += quantity
        product_data[product_name]['revenue'] += quantity * unit_price
    
    # Convert to list of tuples and sort by quantity descending
    products_list = [
        (name, data['quantity'], data['revenue'])
        for name, data in product_data.items()
    ]
    
    # Sort by TotalQuantity (index 1) descending
    products_list.sort(key=lambda x: x[1], reverse=True)
    
    # Return top n
    return products_list[:n]


# ================================================================
# Task 2.1d: Customer Purchase Analysis
# ================================================================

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
    
    # Convert to final format with avg_order_value and sorted products
    result = {}
    for customer_id, data in customer_data.items():
        avg_order = data['total_spent'] / data['purchase_count'] if data['purchase_count'] > 0 else 0
        result[customer_id] = {
            'total_spent': round(data['total_spent'], 2),
            'purchase_count': data['purchase_count'],
            'avg_order_value': round(avg_order, 2),
            'products_bought': sorted(list(data['products']))  # Unique products as sorted list
        }
    
    # Sort by total_spent descending
    sorted_result = dict(
        sorted(result.items(), key=lambda x: x[1]['total_spent'], reverse=True)
    )
    
    return sorted_result


# ================================================================
# Task 2.2a: Daily Sales Trend
# ================================================================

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
    
    # Convert to final format with unique_customers count and sort chronologically
    result = {}
    for date in sorted(date_data.keys()):
        data = date_data[date]
        result[date] = {
            'revenue': round(data['revenue'], 2),
            'transaction_count': data['transaction_count'],
            'unique_customers': len(data['customers'])
        }
    
    return result


# ================================================================
# Task 2.2b: Find Peak Sales Day
# ================================================================

def find_peak_sales_day(transactions: List[Dict]) -> Tuple[str, float, int]:
    """
    Identifies the date with highest revenue.
    
    Args:
        transactions: list of transaction dictionaries
        
    Returns: 
        tuple (date, revenue, transaction_count)
        
    Expected Output Format:
        ('2024-12-15', 185000.0, 12)
    """
    daily_data = daily_sales_trend(transactions)
    
    if not daily_data:
        return ('', 0.0, 0)
    
    # Find the date with highest revenue
    peak_date = max(daily_data.keys(), key=lambda d: daily_data[d]['revenue'])
    peak_stats = daily_data[peak_date]
    
    return (peak_date, peak_stats['revenue'], peak_stats['transaction_count'])


# ================================================================
# Task 2.3a: Low Performing Products
# ================================================================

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


# ================================================================
# Additional Analysis Functions (for main.py compatibility)
# ================================================================

def clean_product_name(name: str) -> str:
    """Remove commas from product names."""
    return name.replace(',', ' ').strip()


def clean_numeric_value(value: str) -> str:
    """Remove commas from numeric values."""
    return value.replace(',', '').strip()


def validate_transaction_id(transaction_id: str) -> bool:
    """Check if TransactionID starts with 'T'."""
    return transaction_id.startswith('T')


def validate_quantity(quantity_str: str) -> Tuple[bool, int]:
    """Validate quantity is a positive integer."""
    try:
        cleaned = clean_numeric_value(quantity_str)
        quantity = int(cleaned)
        return quantity > 0, quantity
    except (ValueError, TypeError):
        return False, 0


def validate_unit_price(price_str: str) -> Tuple[bool, float]:
    """Validate unit price is a positive number."""
    try:
        cleaned = clean_numeric_value(price_str)
        price = float(cleaned)
        return price > 0, price
    except (ValueError, TypeError):
        return False, 0.0


def validate_customer_id(customer_id: str) -> bool:
    """Check if CustomerID is present and not empty."""
    return bool(customer_id and customer_id.strip())


def validate_region(region: str) -> bool:
    """Check if Region is present and not empty."""
    return bool(region and region.strip())


def clean_and_validate_record(record: dict) -> Tuple[bool, dict, str]:
    """Clean and validate a single sales record."""
    if not validate_transaction_id(record.get('TransactionID', '')):
        return False, record, "TransactionID not starting with 'T'"
    
    if not validate_customer_id(record.get('CustomerID', '')):
        return False, record, "Missing CustomerID"
    
    if not validate_region(record.get('Region', '')):
        return False, record, "Missing Region"
    
    qty_valid, quantity = validate_quantity(record.get('Quantity', ''))
    if not qty_valid:
        return False, record, "Quantity <= 0"
    
    price_valid, unit_price = validate_unit_price(record.get('UnitPrice', ''))
    if not price_valid:
        return False, record, "UnitPrice <= 0"
    
    cleaned_product_name = clean_product_name(record.get('ProductName', ''))
    
    cleaned_record = {
        'TransactionID': record['TransactionID'],
        'Date': record['Date'],
        'ProductID': record['ProductID'],
        'ProductName': cleaned_product_name,
        'Quantity': quantity,
        'UnitPrice': unit_price,
        'CustomerID': record['CustomerID'],
        'Region': record['Region'],
        'TotalAmount': quantity * unit_price
    }
    
    return True, cleaned_record, ""


def process_sales_data(raw_records: List[dict]) -> Tuple[List[dict], List[dict]]:
    """Process all sales records - clean and validate."""
    valid_records = []
    invalid_records = []
    
    for record in raw_records:
        is_valid, cleaned_record, error = clean_and_validate_record(record)
        if is_valid:
            valid_records.append(cleaned_record)
        else:
            invalid_records.append({**record, 'error_reason': error})
    
    total = len(raw_records)
    invalid_count = len(invalid_records)
    valid_count = len(valid_records)
    
    print(f"Total records parsed: {total}")
    print(f"Invalid records removed: {invalid_count}")
    print(f"Valid records after cleaning: {valid_count}")
    
    return valid_records, invalid_records


def analyze_by_region(records: List[dict]) -> Dict[str, Dict[str, Any]]:
    """Analyze sales by region."""
    region_stats = defaultdict(lambda: {
        'total_sales': 0,
        'total_quantity': 0,
        'transaction_count': 0,
        'products': set()
    })
    
    for record in records:
        region = record['Region']
        region_stats[region]['total_sales'] += record['TotalAmount']
        region_stats[region]['total_quantity'] += record['Quantity']
        region_stats[region]['transaction_count'] += 1
        region_stats[region]['products'].add(record['ProductID'])
    
    result = {}
    for region, stats in region_stats.items():
        result[region] = {
            'total_sales': round(stats['total_sales'], 2),
            'total_quantity': stats['total_quantity'],
            'transaction_count': stats['transaction_count'],
            'unique_products': len(stats['products']),
            'avg_transaction_value': round(stats['total_sales'] / stats['transaction_count'], 2)
        }
    
    return result


def analyze_by_product(records: List[dict]) -> Dict[str, Dict[str, Any]]:
    """Analyze sales by product."""
    product_stats = defaultdict(lambda: {
        'product_name': '',
        'total_sales': 0,
        'total_quantity': 0,
        'transaction_count': 0
    })
    
    for record in records:
        product_id = record['ProductID']
        product_stats[product_id]['product_name'] = record['ProductName']
        product_stats[product_id]['total_sales'] += record['TotalAmount']
        product_stats[product_id]['total_quantity'] += record['Quantity']
        product_stats[product_id]['transaction_count'] += 1
    
    result = {}
    for product_id, stats in product_stats.items():
        result[product_id] = {
            'product_name': stats['product_name'],
            'total_sales': round(stats['total_sales'], 2),
            'total_quantity': stats['total_quantity'],
            'transaction_count': stats['transaction_count'],
            'avg_price': round(stats['total_sales'] / stats['total_quantity'], 2)
        }
    
    return result


def analyze_by_customer(records: List[dict]) -> Dict[str, Dict[str, Any]]:
    """Analyze sales by customer."""
    customer_stats = defaultdict(lambda: {
        'total_spent': 0,
        'total_items': 0,
        'transaction_count': 0,
        'regions': set(),
        'products_purchased': set()
    })
    
    for record in records:
        customer_id = record['CustomerID']
        customer_stats[customer_id]['total_spent'] += record['TotalAmount']
        customer_stats[customer_id]['total_items'] += record['Quantity']
        customer_stats[customer_id]['transaction_count'] += 1
        customer_stats[customer_id]['regions'].add(record['Region'])
        customer_stats[customer_id]['products_purchased'].add(record['ProductID'])
    
    result = {}
    for customer_id, stats in customer_stats.items():
        result[customer_id] = {
            'total_spent': round(stats['total_spent'], 2),
            'total_items': stats['total_items'],
            'transaction_count': stats['transaction_count'],
            'regions': list(stats['regions']),
            'unique_products': len(stats['products_purchased']),
            'avg_order_value': round(stats['total_spent'] / stats['transaction_count'], 2)
        }
    
    return result


def analyze_by_date(records: List[dict]) -> Dict[str, Dict[str, Any]]:
    """Analyze sales by date."""
    date_stats = defaultdict(lambda: {
        'total_sales': 0,
        'total_quantity': 0,
        'transaction_count': 0
    })
    
    for record in records:
        date = record['Date']
        date_stats[date]['total_sales'] += record['TotalAmount']
        date_stats[date]['total_quantity'] += record['Quantity']
        date_stats[date]['transaction_count'] += 1
    
    result = {}
    for date, stats in sorted(date_stats.items()):
        result[date] = {
            'total_sales': round(stats['total_sales'], 2),
            'total_quantity': stats['total_quantity'],
            'transaction_count': stats['transaction_count']
        }
    
    return result


def get_top_performers(records: List[dict], top_n: int = 5) -> Dict[str, List]:
    """Get top performing products, customers, and regions."""
    product_analysis = analyze_by_product(records)
    customer_analysis_data = analyze_by_customer(records)
    region_analysis = analyze_by_region(records)
    
    top_products = sorted(
        product_analysis.items(),
        key=lambda x: x[1]['total_sales'],
        reverse=True
    )[:top_n]
    
    top_customers = sorted(
        customer_analysis_data.items(),
        key=lambda x: x[1]['total_spent'],
        reverse=True
    )[:top_n]
    
    top_regions = sorted(
        region_analysis.items(),
        key=lambda x: x[1]['total_sales'],
        reverse=True
    )
    
    return {
        'top_products': top_products,
        'top_customers': top_customers,
        'top_regions': top_regions
    }


def get_summary_statistics(records: List[dict]) -> Dict[str, Any]:
    """Get overall summary statistics."""
    if not records:
        return {}
    
    total_sales = sum(r['TotalAmount'] for r in records)
    total_quantity = sum(r['Quantity'] for r in records)
    unique_customers = len(set(r['CustomerID'] for r in records))
    unique_products = len(set(r['ProductID'] for r in records))
    unique_regions = len(set(r['Region'] for r in records))
    
    return {
        'total_transactions': len(records),
        'total_sales': round(total_sales, 2),
        'total_quantity': total_quantity,
        'average_transaction_value': round(total_sales / len(records), 2),
        'unique_customers': unique_customers,
        'unique_products': unique_products,
        'unique_regions': unique_regions
    }
