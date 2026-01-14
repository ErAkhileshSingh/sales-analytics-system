"""
Q3: API Integration
===================
API Handler for fetching external product information

Author: [Your Name]
Assignment: Module 3 - Python Programming
"""

import requests
from typing import Dict, Any, Optional, List


class APIHandler:
    """
    Handler for external API calls.
    
    This class demonstrates API integration by connecting to
    JSONPlaceholder (a free fake API for testing).
    """
    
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
            method: HTTP method (GET/POST)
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
        
        Args:
            product_id: Product ID to fetch
            
        Returns:
            Product information dict or None
        """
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
        for product_id in set(product_ids):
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


def fetch_product_categories() -> Dict[str, str]:
    """
    Fetch product category mappings.
    
    Returns:
        Dictionary mapping product IDs to categories
    """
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


# ============================================================
# DEMONSTRATION / TEST
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("    Q3: API INTEGRATION - DEMONSTRATION")
    print("=" * 70)
    
    # Initialize API handler
    api = APIHandler()
    
    # Check API health
    print("\n" + "-" * 70)
    print("API Health Check")
    print("-" * 70)
    if api.check_api_health():
        print("✓ API is accessible")
    else:
        print("✗ API is not accessible")
    
    # Fetch product info
    print("\n" + "-" * 70)
    print("Fetching Product Information")
    print("-" * 70)
    product_ids = ['P101', 'P102', 'P103']
    for pid in product_ids:
        info = api.fetch_product_info(pid)
        if info:
            print(f"✓ {pid}: {info['title'][:50]}...")
    
    # Get categories
    print("\n" + "-" * 70)
    print("Product Categories")
    print("-" * 70)
    for pid, category in list(fetch_product_categories().items())[:5]:
        print(f"  {pid}: {category}")
    
    # Cleanup
    api.close()
    
    print("\n" + "=" * 70)
    print("    Q3 COMPLETED SUCCESSFULLY!")
    print("=" * 70)
