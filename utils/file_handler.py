"""
File Handler Module
Handles file reading operations with encoding support and error handling.

Part 1: Data File Handler & Preprocessing
"""

import os
from typing import List, Tuple, Dict, Any, Optional


# ================================================================
# Task 1.1: Read Sales Data with Encoding Handling
# ================================================================

def read_sales_data(filename: str) -> List[str]:
    """
    Reads sales data from file handling encoding issues.
    
    Args:
        filename: Path to the sales data file
        
    Returns: 
        list of raw lines (strings), excluding header and empty lines
        
    Expected Output Format:
        ['T001|2024-12-01|P101|Laptop|2|45000|C001|North', ...]
        
    Handles:
        - Different encodings (utf-8, latin-1, cp1252)
        - FileNotFoundError with appropriate error message
        - Skips header row
        - Removes empty lines
    """
    # Check if file exists
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Error: File '{filename}' not found. Please check the file path.")
    
    content = None
    encodings = ['utf-8', 'latin-1', 'cp1252']
    
    # Try different encodings
    for encoding in encodings:
        try:
            with open(filename, 'r', encoding=encoding) as file:
                content = file.read()
            break  # Successfully read, exit loop
        except UnicodeDecodeError:
            continue  # Try next encoding
    
    if content is None:
        raise ValueError(f"Error: Could not decode file '{filename}' with any supported encoding.")
    
    # Split into lines
    lines = content.strip().split('\n')
    
    if not lines:
        return []
    
    # Skip header row (first line) and filter empty lines
    raw_lines = []
    for line in lines[1:]:  # Skip header
        stripped_line = line.strip()
        if stripped_line:  # Skip empty lines
            raw_lines.append(stripped_line)
    
    return raw_lines


# ================================================================
# Task 1.2: Parse and Clean Data
# ================================================================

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
        
    Handles:
        - Split by pipe delimiter |
        - Commas within ProductName (remove or replace)
        - Commas in numeric fields (1,500 → 1500)
        - Convert Quantity to int
        - Convert UnitPrice to float
        - Skip rows with incorrect number of fields
    """
    transactions = []
    expected_fields = 8
    
    for line in raw_lines:
        fields = line.split('|')
        
        # Skip rows with incorrect number of fields
        if len(fields) != expected_fields:
            continue
        
        try:
            # Extract and clean fields
            transaction_id = fields[0].strip()
            date = fields[1].strip()
            product_id = fields[2].strip()
            
            # Handle commas within ProductName (remove commas)
            product_name = fields[3].strip().replace(',', ' ')
            
            # Remove commas from numeric fields and convert
            quantity_str = fields[4].strip().replace(',', '')
            unit_price_str = fields[5].strip().replace(',', '')
            
            customer_id = fields[6].strip()
            region = fields[7].strip()
            
            # Convert to proper types
            quantity = int(quantity_str)  # Convert to int
            unit_price = float(unit_price_str)  # Convert to float
            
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


# ================================================================
# Task 1.3: Data Validation and Filtering
# ================================================================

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
        
        # Transaction is valid, add transaction amount
        trans['Amount'] = trans['Quantity'] * trans['UnitPrice']
        valid_transactions.append(trans)
    
    # Display available regions
    available_regions = sorted(set(t['Region'] for t in valid_transactions))
    print(f"\nAvailable Regions: {', '.join(available_regions)}")
    
    # Display transaction amount range
    if valid_transactions:
        amounts = [t['Amount'] for t in valid_transactions]
        print(f"Transaction Amount Range: ₹{min(amounts):,.2f} - ₹{max(amounts):,.2f}")
    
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
        print(f"After min_amount filter (≥{min_amount}): {len(valid_transactions)} records")
    
    # Filter by max_amount
    if max_amount is not None:
        before_count = len(valid_transactions)
        valid_transactions = [t for t in valid_transactions if t['Amount'] <= max_amount]
        filtered_by_amount_count += before_count - len(valid_transactions)
        print(f"After max_amount filter (≤{max_amount}): {len(valid_transactions)} records")
    
    final_count = len(valid_transactions)
    
    filter_summary = {
        'total_input': total_input,
        'invalid': invalid_count,
        'filtered_by_region': filtered_by_region_count,
        'filtered_by_amount': filtered_by_amount_count,
        'final_count': final_count
    }
    
    return (valid_transactions, invalid_count, filter_summary)


# ================================================================
# Additional Helper Functions (for main.py compatibility)
# ================================================================

def read_sales_file(file_path: str) -> Tuple[List[str], List[str]]:
    """
    Read sales data file with encoding handling.
    Returns tuple of (headers list, data lines list).
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    content = None
    encodings = ['utf-8', 'latin-1', 'cp1252']
    
    for encoding in encodings:
        try:
            with open(file_path, 'r', encoding=encoding) as f:
                content = f.read()
            break
        except UnicodeDecodeError:
            continue
    
    if content is None:
        raise ValueError(f"Could not decode file with any supported encoding")
    
    lines = content.strip().split('\n')
    lines = [line.strip() for line in lines if line.strip()]
    
    if not lines:
        raise ValueError("File contains no data")
    
    headers = lines[0].split('|')
    data_lines = lines[1:]
    
    return headers, data_lines


def parse_line(line: str, expected_fields: int = 8) -> Optional[Dict]:
    """Parse a single line of sales data."""
    fields = line.split('|')
    
    if len(fields) != expected_fields:
        return None
    
    return {
        'TransactionID': fields[0].strip(),
        'Date': fields[1].strip(),
        'ProductID': fields[2].strip(),
        'ProductName': fields[3].strip(),
        'Quantity': fields[4].strip(),
        'UnitPrice': fields[5].strip(),
        'CustomerID': fields[6].strip(),
        'Region': fields[7].strip()
    }


def save_report(file_path: str, content: str) -> bool:
    """Save report content to file."""
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"Error saving report: {e}")
        return False


def save_cleaned_data(file_path: str, headers: List[str], records: List[dict]) -> bool:
    """Save cleaned data to a file."""
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write('|'.join(headers) + '\n')
            for record in records:
                row = [str(record.get(h, '')) for h in headers]
                f.write('|'.join(row) + '\n')
        return True
    except Exception as e:
        print(f"Error saving cleaned data: {e}")
        return False
