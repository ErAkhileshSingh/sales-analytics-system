"""
Q3: API Integration
====================
API Handler for fetching product data from DummyJSON API
and enriching sales transaction data.

Author: [Your Name]
Assignment: Module 3 - Python Programming
"""

import requests
from typing import Dict, Any, Optional, List
import os


# ============================================================
# Task 3.1: Fetch Product Details
# ============================================================

def fetch_all_products() -> List[Dict[str, Any]]:
    """
    Fetches all products from DummyJSON API

    Returns: list of product dictionaries with keys:
        - id, title, category, brand, price, rating
    """
    try:
        # Fetch all available products (use limit=100)
        response = requests.get('https://dummyjson.com/products?limit=100', timeout=10)
        response.raise_for_status()
        
        data = response.json()
        products = data.get('products', [])
        
        # Extract only the required fields
        result = []
        for product in products:
            result.append({
                'id': product.get('id'),
                'title': product.get('title'),
                'category': product.get('category'),
                'brand': product.get('brand'),
                'price': product.get('price'),
                'rating': product.get('rating')
            })
        
        print(f"✓ Successfully fetched {len(result)} products from DummyJSON API")
        return result
        
    except requests.exceptions.Timeout:
        print("✗ API request timed out")
        return []
    except requests.exceptions.ConnectionError:
        print("✗ Connection error - could not reach DummyJSON API")
        return []
    except requests.exceptions.HTTPError as e:
        print(f"✗ HTTP error occurred: {e}")
        return []
    except requests.exceptions.RequestException as e:
        print(f"✗ Request failed: {e}")
        return []
    except ValueError as e:
        print(f"✗ Invalid JSON response: {e}")
        return []


def create_product_mapping(api_products: List[Dict[str, Any]]) -> Dict[int, Dict[str, Any]]:
    """
    Creates a mapping of product IDs to product info

    Parameters:
    - api_products: list of products from fetch_all_products()

    Returns: dictionary mapping product IDs (int) to product info dict
        {
            1: {'title': 'iPhone 9', 'category': 'smartphones', 'brand': 'Apple', 'rating': 4.69},
            2: {'title': 'iPhone X', 'category': 'smartphones', 'brand': 'Apple', 'rating': 4.44},
            ...
        }
    """
    mapping = {}
    
    for product in api_products:
        product_id = product.get('id')
        if product_id is not None:
            mapping[product_id] = {
                'title': product.get('title'),
                'category': product.get('category'),
                'brand': product.get('brand'),
                'rating': product.get('rating')
            }
    
    return mapping


# ============================================================
# Task 3.2: Enrich Sales Data
# ============================================================

def enrich_sales_data(transactions: List[Dict[str, Any]], 
                      product_mapping: Dict[int, Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Enriches transaction data with API product information

    Parameters:
    - transactions: list of transaction dictionaries
    - product_mapping: dictionary from create_product_mapping()

    Returns: list of enriched transaction dictionaries with new fields:
        - API_Category
        - API_Brand
        - API_Rating
        - API_Match (True if enrichment successful, False otherwise)
    """
    enriched_transactions = []
    matched_count = 0
    unmatched_count = 0
    
    for transaction in transactions:
        # Create a copy of the original transaction
        enriched = transaction.copy()
        
        # Extract numeric ID from ProductID (P101 → 101, P5 → 5)
        product_id_str = transaction.get('ProductID', '')
        try:
            # Remove 'P' prefix and convert to integer
            numeric_id = int(product_id_str.replace('P', '').replace('p', ''))
        except (ValueError, AttributeError):
            numeric_id = None
        
        # Check if ID exists in product_mapping
        if numeric_id is not None and numeric_id in product_mapping:
            product_info = product_mapping[numeric_id]
            enriched['API_Category'] = product_info.get('category')
            enriched['API_Brand'] = product_info.get('brand')
            enriched['API_Rating'] = product_info.get('rating')
            enriched['API_Match'] = True
            matched_count += 1
        else:
            # ID doesn't exist - set API_Match to False and other fields to None
            enriched['API_Category'] = None
            enriched['API_Brand'] = None
            enriched['API_Rating'] = None
            enriched['API_Match'] = False
            unmatched_count += 1
        
        enriched_transactions.append(enriched)
    
    print(f"  Enrichment Summary:")
    print(f"    - Matched: {matched_count} transactions")
    print(f"    - Unmatched: {unmatched_count} transactions")
    
    return enriched_transactions


def save_enriched_data(enriched_transactions: List[Dict[str, Any]], 
                       filename: str = 'data/enriched_sales_data.txt') -> bool:
    """
    Saves enriched transactions back to file in pipe-delimited format.

    Parameters:
    - enriched_transactions: list of enriched transaction dicts
    - filename: output file path (default: data/enriched_sales_data.txt)

    Returns: True if save successful, False otherwise
    """
    if not enriched_transactions:
        print("✗ No transactions to save")
        return False
    
    try:
        # Define the header columns (original + new API fields)
        header_columns = [
            'TransactionID', 'Date', 'ProductID', 'ProductName', 
            'Quantity', 'UnitPrice', 'CustomerID', 'Region',
            'API_Category', 'API_Brand', 'API_Rating', 'API_Match'
        ]
        
        # Get the directory of the current script to resolve relative path
        script_dir = os.path.dirname(os.path.abspath(__file__))
        project_dir = os.path.dirname(script_dir)
        output_path = os.path.join(project_dir, filename)
        
        # Ensure the output directory exists
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            # Write header
            f.write('|'.join(header_columns) + '\n')
            
            # Write each transaction
            for trans in enriched_transactions:
                row_values = []
                for col in header_columns:
                    value = trans.get(col, '')
                    # Handle None values appropriately
                    if value is None:
                        value = 'None'
                    row_values.append(str(value))
                f.write('|'.join(row_values) + '\n')
        
        print(f"✓ Saved {len(enriched_transactions)} enriched transactions to: {output_path}")
        return True
        
    except IOError as e:
        print(f"✗ Error saving file: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False


# ============================================================
# DEMONSTRATION / TEST
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("    Q3: API INTEGRATION - DEMONSTRATION")
    print("=" * 70)
    
    # Task 3.1a: Fetch all products
    print("\n" + "-" * 70)
    print("Task 3.1a: Fetching All Products from DummyJSON API")
    print("-" * 70)
    products = fetch_all_products()
    if products:
        print(f"\nSample products (first 3):")
        for p in products[:3]:
            print(f"  ID: {p['id']}, Title: {p['title']}, Category: {p['category']}")
    
    # Task 3.1b: Create product mapping
    print("\n" + "-" * 70)
    print("Task 3.1b: Creating Product Mapping")
    print("-" * 70)
    product_mapping = create_product_mapping(products)
    print(f"Created mapping for {len(product_mapping)} products")
    print("\nSample mapping entries:")
    for pid in list(product_mapping.keys())[:3]:
        print(f"  {pid}: {product_mapping[pid]}")
    
    # Load sample transactions for testing
    print("\n" + "-" * 70)
    print("Task 3.2: Enriching Sales Data")
    print("-" * 70)
    
    # Create sample transactions for demonstration
    sample_transactions = [
        {
            'TransactionID': 'T001',
            'Date': '2024-12-01',
            'ProductID': 'P1',  # Maps to product ID 1
            'ProductName': 'Laptop',
            'Quantity': 2,
            'UnitPrice': 45000.0,
            'CustomerID': 'C001',
            'Region': 'North'
        },
        {
            'TransactionID': 'T002',
            'Date': '2024-12-02',
            'ProductID': 'P5',  # Maps to product ID 5
            'ProductName': 'Mouse',
            'Quantity': 5,
            'UnitPrice': 801,
            'CustomerID': 'C008',
            'Region': 'South'
        },
        {
            'TransactionID': 'T003',
            'Date': '2024-12-03',
            'ProductID': 'P999',  # Does not exist - should show API_Match: False
            'ProductName': 'Unknown Product',
            'Quantity': 1,
            'UnitPrice': 100,
            'CustomerID': 'C010',
            'Region': 'East'
        }
    ]
    
    print(f"Processing {len(sample_transactions)} sample transactions...")
    enriched = enrich_sales_data(sample_transactions, product_mapping)
    
    print("\nEnriched transaction samples:")
    for t in enriched:
        print(f"  {t['TransactionID']} | ProductID: {t['ProductID']} | "
              f"API_Category: {t['API_Category']} | API_Brand: {t['API_Brand']} | "
              f"API_Match: {t['API_Match']}")
    
    # Save enriched data
    print("\n" + "-" * 70)
    print("Saving Enriched Data")
    print("-" * 70)
    save_enriched_data(enriched)
    
    print("\n" + "=" * 70)
    print("    Q3 COMPLETED SUCCESSFULLY!")
    print("=" * 70)
