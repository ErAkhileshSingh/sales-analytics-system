"""
API Handler Module
Handles external API integration for fetching product information.
"""

import requests
from typing import Dict, Any, Optional, List


class APIHandler:
    """Handler for external API calls."""
    
    def __init__(self, base_url: str = "https://jsonplaceholder.typicode.com"):
        """
        Initialize API handler.
        
        Args:
            base_url: Base URL for API calls
        """
        self.base_url = base_url
        self.session = requests.Session()
        self.timeout = 10  # seconds
    
    def _make_request(self, endpoint: str, method: str = "GET", 
                      params: Optional[Dict] = None) -> Optional[Dict]:
        """
        Make HTTP request to API.
        
        Args:
            endpoint: API endpoint
            method: HTTP method
            params: Query parameters
            
        Returns:
            Response JSON or None if failed
        """
        url = f"{self.base_url}/{endpoint}"
        
        try:
            if method == "GET":
                response = self.session.get(url, params=params, timeout=self.timeout)
            else:
                response = self.session.post(url, json=params, timeout=self.timeout)
            
            response.raise_for_status()
            return response.json()
            
        except requests.exceptions.Timeout:
            print(f"API request timed out: {url}")
            return None
        except requests.exceptions.ConnectionError:
            print(f"Connection error for API: {url}")
            return None
        except requests.exceptions.HTTPError as e:
            print(f"HTTP error: {e}")
            return None
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            return None
        except ValueError as e:
            print(f"Invalid JSON response: {e}")
            return None
    
    def fetch_product_info(self, product_id: str) -> Optional[Dict[str, Any]]:
        """
        Fetch product information from API.
        
        Note: Using JSONPlaceholder as a demo API.
        In production, this would connect to actual product API.
        
        Args:
            product_id: Product ID to fetch
            
        Returns:
            Product information dict or None
        """
        # Using posts endpoint as demo (simulating product API)
        # Extract numeric part from product_id (e.g., "P101" -> 1)
        try:
            numeric_id = int(product_id.replace('P', '')) % 100
            if numeric_id == 0:
                numeric_id = 1
        except ValueError:
            numeric_id = 1
        
        data = self._make_request(f"posts/{numeric_id}")
        
        if data:
            return {
                'product_id': product_id,
                'title': data.get('title', 'Unknown Product'),
                'description': data.get('body', 'No description available'),
                'api_id': data.get('id')
            }
        return None
    
    def fetch_multiple_products(self, product_ids: List[str]) -> Dict[str, Dict]:
        """
        Fetch information for multiple products.
        
        Args:
            product_ids: List of product IDs
            
        Returns:
            Dictionary mapping product_id to product info
        """
        results = {}
        for product_id in set(product_ids):  # Use set to avoid duplicates
            info = self.fetch_product_info(product_id)
            if info:
                results[product_id] = info
        return results
    
    def check_api_health(self) -> bool:
        """
        Check if API is accessible.
        
        Returns:
            True if API is healthy, False otherwise
        """
        try:
            response = self.session.get(
                f"{self.base_url}/posts/1", 
                timeout=self.timeout
            )
            return response.status_code == 200
        except Exception:
            return False
    
    def close(self):
        """Close the session."""
        self.session.close()


def fetch_exchange_rates(base_currency: str = "USD") -> Optional[Dict[str, float]]:
    """
    Fetch exchange rates (demo function).
    
    In production, this would connect to an actual exchange rate API.
    
    Args:
        base_currency: Base currency code
        
    Returns:
        Dictionary of exchange rates or None
    """
    # Demo exchange rates (in production, fetch from real API)
    demo_rates = {
        "USD": 1.0,
        "EUR": 0.85,
        "GBP": 0.73,
        "INR": 83.12,
        "JPY": 149.50
    }
    
    print(f"Note: Using demo exchange rates for {base_currency}")
    return demo_rates


def fetch_product_categories() -> Dict[str, str]:
    """
    Fetch product category mappings.
    
    Returns:
        Dictionary mapping product IDs to categories
    """
    # Demo category mappings based on product IDs
    categories = {
        "P101": "Electronics - Computers",
        "P102": "Electronics - Peripherals",
        "P103": "Electronics - Peripherals",
        "P104": "Electronics - Displays",
        "P105": "Electronics - Peripherals",
        "P106": "Electronics - Audio",
        "P107": "Electronics - Accessories",
        "P108": "Electronics - Storage",
        "P109": "Electronics - Peripherals",
        "P110": "Electronics - Power"
    }
    return categories


# ================================================================
# Part 3: DummyJSON API Integration Functions
# ================================================================

def fetch_all_products() -> List[Dict[str, Any]]:
    """
    Fetches all products from DummyJSON API.
    
    Returns: list of product dictionaries with keys:
        - id, title, category, brand, price, rating
    """
    try:
        response = requests.get('https://dummyjson.com/products?limit=100', timeout=10)
        response.raise_for_status()
        
        data = response.json()
        products = data.get('products', [])
        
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
        
        print(f"Successfully fetched {len(result)} products from DummyJSON API")
        return result
        
    except requests.exceptions.RequestException as e:
        print(f"API error: {e}")
        return []


def create_product_mapping(api_products: List[Dict[str, Any]]) -> Dict[int, Dict[str, Any]]:
    """
    Creates a mapping of product IDs to product info.
    
    Parameters:
    - api_products: list of products from fetch_all_products()
    
    Returns: dictionary mapping product IDs (int) to product info dict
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


def enrich_sales_data(transactions: List[Dict[str, Any]], 
                      product_mapping: Dict[int, Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Enriches transaction data with API product information.
    
    Parameters:
    - transactions: list of transaction dictionaries
    - product_mapping: dictionary from create_product_mapping()
    
    Returns: list of enriched transaction dictionaries with new fields:
        - API_Category, API_Brand, API_Rating, API_Match
    """
    enriched_transactions = []
    matched_count = 0
    
    for transaction in transactions:
        enriched = transaction.copy()
        
        product_id_str = transaction.get('ProductID', '')
        try:
            numeric_id = int(product_id_str.replace('P', '').replace('p', ''))
        except (ValueError, AttributeError):
            numeric_id = None
        
        if numeric_id is not None and numeric_id in product_mapping:
            product_info = product_mapping[numeric_id]
            enriched['API_Category'] = product_info.get('category')
            enriched['API_Brand'] = product_info.get('brand')
            enriched['API_Rating'] = product_info.get('rating')
            enriched['API_Match'] = True
            matched_count += 1
        else:
            enriched['API_Category'] = None
            enriched['API_Brand'] = None
            enriched['API_Rating'] = None
            enriched['API_Match'] = False
        
        enriched_transactions.append(enriched)
    
    print(f"Enrichment: {matched_count}/{len(enriched_transactions)} matched")
    return enriched_transactions


def save_enriched_data(enriched_transactions: List[Dict[str, Any]], 
                       filename: str = 'data/enriched_sales_data.txt') -> bool:
    """
    Saves enriched transactions back to file in pipe-delimited format.
    """
    import os
    
    if not enriched_transactions:
        print("No transactions to save")
        return False
    
    try:
        header_columns = [
            'TransactionID', 'Date', 'ProductID', 'ProductName', 
            'Quantity', 'UnitPrice', 'CustomerID', 'Region',
            'API_Category', 'API_Brand', 'API_Rating', 'API_Match'
        ]
        
        script_dir = os.path.dirname(os.path.abspath(__file__))
        project_dir = os.path.dirname(script_dir)
        output_path = os.path.join(project_dir, filename)
        
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write('|'.join(header_columns) + '\n')
            
            for trans in enriched_transactions:
                row_values = []
                for col in header_columns:
                    value = trans.get(col, '')
                    if value is None:
                        value = 'None'
                    row_values.append(str(value))
                f.write('|'.join(row_values) + '\n')
        
        print(f"Saved {len(enriched_transactions)} enriched transactions to: {output_path}")
        return True
        
    except Exception as e:
        print(f"Error saving file: {e}")
        return False


# ================================================================
# Part 4: Report Generation Function
# ================================================================

def generate_sales_report(transactions: List[Dict[str, Any]], 
                          enriched_transactions: List[Dict[str, Any]] = None,
                          output_file: str = 'output/sales_report.txt') -> bool:
    """
    Generates a comprehensive formatted text report with 8 sections.
    """
    import os
    from datetime import datetime
    from collections import defaultdict
    
    if not transactions:
        print("No transactions to generate report")
        return False
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(script_dir)
    output_path = os.path.join(project_dir, output_file)
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            # Section 1: Header
            f.write("=" * 60 + "\n")
            f.write("              SALES ANALYTICS REPORT\n")
            f.write("=" * 60 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Records Processed: {len(transactions)}\n")
            f.write("=" * 60 + "\n\n")
            
            # Section 2: Overall Summary
            total_revenue = sum(t.get('Quantity', 0) * t.get('UnitPrice', 0) for t in transactions)
            total_trans = len(transactions)
            avg_order = total_revenue / total_trans if total_trans > 0 else 0
            
            dates = [t.get('Date', '') for t in transactions if t.get('Date')]
            date_start = min(dates) if dates else 'N/A'
            date_end = max(dates) if dates else 'N/A'
            
            f.write("OVERALL SUMMARY\n")
            f.write("-" * 60 + "\n")
            f.write(f"Total Revenue:        Rs.{total_revenue:,.2f}\n")
            f.write(f"Total Transactions:   {total_trans}\n")
            f.write(f"Average Order Value:  Rs.{avg_order:,.2f}\n")
            f.write(f"Date Range:           {date_start} to {date_end}\n\n")
            
            # Section 3: Region-wise Performance
            region_data = defaultdict(lambda: {'total_sales': 0.0, 'transaction_count': 0})
            for t in transactions:
                region = t.get('Region', 'Unknown')
                amount = t.get('Quantity', 0) * t.get('UnitPrice', 0)
                region_data[region]['total_sales'] += amount
                region_data[region]['transaction_count'] += 1
            
            f.write("REGION-WISE PERFORMANCE\n")
            f.write("-" * 60 + "\n")
            f.write(f"{'Region':<12} {'Sales':>15} {'% of Total':>12} {'Transactions':>14}\n")
            f.write("-" * 60 + "\n")
            
            for region, stats in sorted(region_data.items(), key=lambda x: x[1]['total_sales'], reverse=True):
                pct = (stats['total_sales'] / total_revenue * 100) if total_revenue > 0 else 0
                f.write(f"{region:<12} Rs.{stats['total_sales']:>12,.2f} {pct:>10.2f}% {stats['transaction_count']:>14}\n")
            f.write("\n")
            
            # Section 4: Top 5 Products
            product_data = defaultdict(lambda: {'quantity': 0, 'revenue': 0.0})
            for t in transactions:
                name = t.get('ProductName', 'Unknown')
                qty = t.get('Quantity', 0)
                revenue = qty * t.get('UnitPrice', 0)
                product_data[name]['quantity'] += qty
                product_data[name]['revenue'] += revenue
            
            top_products = sorted(product_data.items(), key=lambda x: x[1]['quantity'], reverse=True)[:5]
            
            f.write("TOP 5 PRODUCTS\n")
            f.write("-" * 60 + "\n")
            f.write(f"{'Rank':<6} {'Product Name':<25} {'Qty Sold':>10} {'Revenue':>15}\n")
            f.write("-" * 60 + "\n")
            for i, (name, stats) in enumerate(top_products, 1):
                display_name = name[:22] + "..." if len(name) > 25 else name
                f.write(f"{i:<6} {display_name:<25} {stats['quantity']:>10} Rs.{stats['revenue']:>12,.2f}\n")
            f.write("\n")
            
            # Section 5: Top 5 Customers
            customer_data = defaultdict(lambda: {'total_spent': 0.0, 'purchase_count': 0})
            for t in transactions:
                cust_id = t.get('CustomerID', 'Unknown')
                amount = t.get('Quantity', 0) * t.get('UnitPrice', 0)
                customer_data[cust_id]['total_spent'] += amount
                customer_data[cust_id]['purchase_count'] += 1
            
            top_customers = sorted(customer_data.items(), key=lambda x: x[1]['total_spent'], reverse=True)[:5]
            
            f.write("TOP 5 CUSTOMERS\n")
            f.write("-" * 60 + "\n")
            f.write(f"{'Rank':<6} {'Customer ID':<15} {'Total Spent':>18} {'Order Count':>12}\n")
            f.write("-" * 60 + "\n")
            for i, (cust_id, stats) in enumerate(top_customers, 1):
                f.write(f"{i:<6} {cust_id:<15} Rs.{stats['total_spent']:>15,.2f} {stats['purchase_count']:>12}\n")
            f.write("\n")
            
            # Section 6: Daily Sales Trend
            date_data = defaultdict(lambda: {'revenue': 0.0, 'transaction_count': 0, 'customers': set()})
            for t in transactions:
                date = t.get('Date', 'Unknown')
                amount = t.get('Quantity', 0) * t.get('UnitPrice', 0)
                cust_id = t.get('CustomerID', 'Unknown')
                date_data[date]['revenue'] += amount
                date_data[date]['transaction_count'] += 1
                date_data[date]['customers'].add(cust_id)
            
            f.write("DAILY SALES TREND\n")
            f.write("-" * 60 + "\n")
            f.write(f"{'Date':<12} {'Revenue':>18} {'Transactions':>14} {'Unique Customers':>14}\n")
            f.write("-" * 60 + "\n")
            for date in sorted(date_data.keys()):
                stats = date_data[date]
                f.write(f"{date:<12} Rs.{stats['revenue']:>15,.2f} {stats['transaction_count']:>14} {len(stats['customers']):>14}\n")
            f.write("\n")
            
            # Section 7: Product Performance Analysis
            peak_date = max(date_data.keys(), key=lambda d: date_data[d]['revenue']) if date_data else 'N/A'
            peak_stats = date_data.get(peak_date, {'revenue': 0, 'transaction_count': 0})
            
            f.write("PRODUCT PERFORMANCE ANALYSIS\n")
            f.write("-" * 60 + "\n")
            f.write(f"Best Selling Day: {peak_date}\n")
            f.write(f"  - Revenue: Rs.{peak_stats['revenue']:,.2f}\n")
            f.write(f"  - Transactions: {peak_stats['transaction_count']}\n\n")
            
            low_performers = [(name, stats['quantity'], stats['revenue']) 
                             for name, stats in product_data.items() if stats['quantity'] < 10]
            low_performers.sort(key=lambda x: x[1])
            
            f.write("Low Performing Products (Quantity < 10):\n")
            if low_performers:
                for name, qty, rev in low_performers[:5]:
                    f.write(f"  - {name}: {qty} units, Rs.{rev:,.2f}\n")
            else:
                f.write("  - None identified\n")
            f.write("\n")
            
            f.write("Average Transaction Value by Region:\n")
            for region, stats in sorted(region_data.items(), key=lambda x: x[1]['total_sales'], reverse=True):
                if stats['transaction_count'] > 0:
                    avg = stats['total_sales'] / stats['transaction_count']
                    f.write(f"  - {region}: Rs.{avg:,.2f}\n")
            f.write("\n")
            
            # Section 8: API Enrichment Summary
            f.write("API ENRICHMENT SUMMARY\n")
            f.write("-" * 60 + "\n")
            
            if enriched_transactions:
                total_enriched = len(enriched_transactions)
                matched = sum(1 for t in enriched_transactions if t.get('API_Match', False))
                success_rate = (matched / total_enriched * 100) if total_enriched > 0 else 0
                
                f.write(f"Total Products Processed:     {total_enriched}\n")
                f.write(f"Successfully Enriched:        {matched}\n")
                f.write(f"Success Rate:                 {success_rate:.2f}%\n\n")
                
                f.write("Products That Couldn't Be Enriched:\n")
                unenriched = set(f"{t.get('ProductID', 'Unknown')} - {t.get('ProductName', 'Unknown')}"
                                for t in enriched_transactions if not t.get('API_Match', False))
                if unenriched:
                    for product in sorted(unenriched)[:10]:
                        f.write(f"  - {product}\n")
                else:
                    f.write("  - All products successfully enriched\n")
            else:
                f.write("No enriched data available.\n")
                f.write("Run API enrichment to populate this section.\n")
            
            f.write("\n" + "=" * 60 + "\n")
            f.write("              END OF REPORT\n")
            f.write("=" * 60 + "\n")
        
        print(f"Report generated successfully: {output_path}")
        return True
        
    except Exception as e:
        print(f"Error writing report: {e}")
        return False

