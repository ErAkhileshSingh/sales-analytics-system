"""
Q1: File Handler & Preprocessing
=================================
Task 1.1: Read Sales Data with Encoding Handling
Task 1.2: Parse and Clean Data
Task 1.3: Data Validation and Filtering

Author: [Your Name]
Assignment: Module 3 - Python Programming
"""

import os
from typing import List, Tuple, Dict, Any, Optional


# ============================================================
# TASK 1.1: Read Sales Data with Encoding Handling (10 points)
# ============================================================

def read_sales_data(filename: str) -> List[str]:
    """
    Reads sales data from file handling encoding issues.
    
    Args:
        filename: Path to the sales data file
        
    Returns: 
        list of raw lines (strings), excluding header and empty lines
        
    Expected Output Format:
        ['T001|2024-12-01|P101|Laptop|2|45000|C001|North', ...]
        
    Evaluation Criteria:
        ✓ Successfully reads non-UTF-8 encoded file (5 points)
        ✓ Returns list with exactly 50-100 transaction lines (3 points)
        ✓ Proper error handling for FileNotFoundError (2 points)
    """
    # Check if file exists - Handle FileNotFoundError
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Error: File '{filename}' not found. Please check the file path.")
    
    content = None
    # Try different encodings: utf-8, latin-1, cp1252
    encodings = ['utf-8', 'latin-1', 'cp1252']
    
    for encoding in encodings:
        try:
            with open(filename, 'r', encoding=encoding) as file:
                content = file.read()
            break  # Successfully read
        except UnicodeDecodeError:
            continue  # Try next encoding
    
    if content is None:
        raise ValueError(f"Error: Could not decode file with any supported encoding.")
    
    # Split into lines
    lines = content.strip().split('\n')
    
    if not lines:
        return []
    
    # Skip header row (first line) and filter empty lines
    raw_lines = []
    for line in lines[1:]:  # Skip header
        stripped_line = line.strip()
        if stripped_line:  # Remove empty lines
            raw_lines.append(stripped_line)
    
    return raw_lines


# ============================================================
# TASK 1.2: Parse and Clean Data (15 points)
# ============================================================

def parse_transactions(raw_lines: List[str]) -> List[Dict[str, Any]]:
    """
    Parses raw lines into clean list of dictionaries.
    
    Args:
        raw_lines: List of raw pipe-delimited strings
        
    Returns: 
        list of dictionaries with keys:
        ['TransactionID', 'Date', 'ProductID', 'ProductName',
         'Quantity', 'UnitPrice', 'CustomerID', 'Region']
         
    Expected Output Format:
        [
            {
                'TransactionID': 'T001',
                'Date': '2024-12-01',
                'ProductID': 'P101',
                'ProductName': 'Laptop',
                'Quantity': 2,        # int type
                'UnitPrice': 45000.0, # float type
                'CustomerID': 'C001',
                'Region': 'North'
            },
            ...
        ]
        
    Evaluation Criteria:
        ✓ Correctly parses all valid transactions (5 points)
        ✓ Handles commas in ProductName field (3 points)
        ✓ Handles commas in numeric fields (1,500 → 1500) (3 points)
        ✓ Correct data types (Quantity as int, UnitPrice as float) (4 points)
    """
    transactions = []
    expected_fields = 8
    
    for line in raw_lines:
        # Split by pipe delimiter
        fields = line.split('|')
        
        # Skip rows with incorrect number of fields
        if len(fields) != expected_fields:
            continue
        
        try:
            # Extract fields
            transaction_id = fields[0].strip()
            date = fields[1].strip()
            product_id = fields[2].strip()
            
            # Handle commas within ProductName (remove or replace)
            product_name = fields[3].strip().replace(',', ' ')
            
            # Remove commas from numeric fields and convert
            quantity_str = fields[4].strip().replace(',', '')
            unit_price_str = fields[5].strip().replace(',', '')
            
            customer_id = fields[6].strip()
            region = fields[7].strip()
            
            # Convert to proper types
            quantity = int(quantity_str)      # Convert Quantity to int
            unit_price = float(unit_price_str)  # Convert UnitPrice to float
            
            transaction = {
                'TransactionID': transaction_id,
                'Date': date,
                'ProductID': product_id,
                'ProductName': product_name,
                'Quantity': quantity,
                'UnitPrice': unit_price,
                'CustomerID': customer_id,
                'Region': region
            }
            
            transactions.append(transaction)
            
        except (ValueError, IndexError):
            # Skip rows that can't be parsed properly
            continue
    
    return transactions


# ============================================================
# TASK 1.3: Data Validation and Filtering (12 points)
# ============================================================

def validate_and_filter(
    transactions: List[Dict[str, Any]], 
    region: Optional[str] = None, 
    min_amount: Optional[float] = None, 
    max_amount: Optional[float] = None
) -> Tuple[List[Dict[str, Any]], int, Dict[str, Any]]:
    """
    Validates transactions and applies optional filters.
    
    Parameters:
        transactions: list of transaction dictionaries
        region: filter by specific region (optional)
        min_amount: minimum transaction amount (Quantity * UnitPrice) (optional)
        max_amount: maximum transaction amount (optional)
        
    Returns: 
        tuple (valid_transactions, invalid_count, filter_summary)
        
    Expected Output Format:
        (
            [list of valid filtered transactions],
            5,  # count of invalid transactions
            {
                'total_input': 100,
                'invalid': 5,
                'filtered_by_region': 20,
                'filtered_by_amount': 10,
                'final_count': 65
            }
        )
        
    Validation Rules:
        - Quantity must be > 0
        - UnitPrice must be > 0
        - All required fields must be present
        - TransactionID must start with 'T'
        - ProductID must start with 'P'
        - CustomerID must start with 'C'
        
    Evaluation Criteria:
        ✓ Validates all required conditions (4 points)
        ✓ Filter functionality works correctly (3 points)
        ✓ Displays available options to user (regions, amount range) (2 points)
        ✓ Returns correct counts and summary (3 points)
    """
    total_input = len(transactions)
    valid_transactions = []
    invalid_count = 0
    
    required_fields = ['TransactionID', 'Date', 'ProductID', 'ProductName', 
                       'Quantity', 'UnitPrice', 'CustomerID', 'Region']
    
    # Step 1: Validate transactions
    for trans in transactions:
        is_valid = True
        
        # Check all required fields are present and not empty
        for field in required_fields:
            if field not in trans or trans[field] == '' or trans[field] is None:
                is_valid = False
                break
        
        if not is_valid:
            invalid_count += 1
            continue
        
        # Quantity must be > 0
        if trans['Quantity'] <= 0:
            invalid_count += 1
            continue
        
        # UnitPrice must be > 0
        if trans['UnitPrice'] <= 0:
            invalid_count += 1
            continue
        
        # TransactionID must start with 'T'
        if not str(trans['TransactionID']).startswith('T'):
            invalid_count += 1
            continue
        
        # ProductID must start with 'P'
        if not str(trans['ProductID']).startswith('P'):
            invalid_count += 1
            continue
        
        # CustomerID must start with 'C'
        if not str(trans['CustomerID']).startswith('C'):
            invalid_count += 1
            continue
        
        # Calculate transaction amount
        trans['Amount'] = trans['Quantity'] * trans['UnitPrice']
        valid_transactions.append(trans)
    
    # Display available regions to user
    available_regions = sorted(set(t['Region'] for t in valid_transactions))
    print(f"\nAvailable Regions: {', '.join(available_regions)}")
    
    # Display transaction amount range
    if valid_transactions:
        amounts = [t['Amount'] for t in valid_transactions]
        print(f"Transaction Amount Range: {min(amounts):,.2f} - {max(amounts):,.2f}")
    
    # Step 2: Apply filters
    filtered_by_region_count = 0
    filtered_by_amount_count = 0
    
    # Filter by region
    if region:
        before_count = len(valid_transactions)
        valid_transactions = [t for t in valid_transactions if t['Region'] == region]
        filtered_by_region_count = before_count - len(valid_transactions)
        print(f"After region filter ({region}): {len(valid_transactions)} records")
    
    # Filter by min_amount
    if min_amount is not None:
        before_count = len(valid_transactions)
        valid_transactions = [t for t in valid_transactions if t['Amount'] >= min_amount]
        filtered_by_amount_count += before_count - len(valid_transactions)
    
    # Filter by max_amount
    if max_amount is not None:
        before_count = len(valid_transactions)
        valid_transactions = [t for t in valid_transactions if t['Amount'] <= max_amount]
        filtered_by_amount_count += before_count - len(valid_transactions)
    
    # Create filter summary
    filter_summary = {
        'total_input': total_input,
        'invalid': invalid_count,
        'filtered_by_region': filtered_by_region_count,
        'filtered_by_amount': filtered_by_amount_count,
        'final_count': len(valid_transactions)
    }
    
    return (valid_transactions, invalid_count, filter_summary)


# ============================================================
# DEMONSTRATION / TEST
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("    Q1: FILE HANDLER & PREPROCESSING - DEMONSTRATION")
    print("=" * 70)
    
    # Get data file path
    import sys
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_file = os.path.join(script_dir, '..', 'data', 'sales_data.txt')
    
    # Task 1.1: Read Sales Data
    print("\n" + "-" * 70)
    print("TASK 1.1: read_sales_data()")
    print("-" * 70)
    raw_lines = read_sales_data(data_file)
    print(f"✓ Lines returned: {len(raw_lines)}")
    print(f"✓ Sample: {raw_lines[0][:60]}...")
    
    # Task 1.2: Parse Transactions
    print("\n" + "-" * 70)
    print("TASK 1.2: parse_transactions()")
    print("-" * 70)
    transactions = parse_transactions(raw_lines)
    print(f"✓ Transactions parsed: {len(transactions)}")
    print(f"✓ Quantity type: {type(transactions[0]['Quantity']).__name__}")
    print(f"✓ UnitPrice type: {type(transactions[0]['UnitPrice']).__name__}")
    
    # Task 1.3: Validate and Filter
    print("\n" + "-" * 70)
    print("TASK 1.3: validate_and_filter()")
    print("-" * 70)
    valid_trans, invalid_count, summary = validate_and_filter(transactions)
    
    print(f"\n✓ Total records parsed: {summary['total_input']}")
    print(f"✓ Invalid records removed: {summary['invalid']}")
    print(f"✓ Valid records after cleaning: {summary['final_count']}")
    
    print("\n" + "=" * 70)
    print("    Q1 COMPLETED SUCCESSFULLY!")
    print("=" * 70)
