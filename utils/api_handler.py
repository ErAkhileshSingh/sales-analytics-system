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
