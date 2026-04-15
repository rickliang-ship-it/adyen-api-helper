import requests
from typing import Dict, Any
from config import settings

class AdyenClient:
    def __init__(self):
        self.api_key = settings.adyen_api_key
        self.merchant_account = settings.adyen_merchant_account
        self.base_url = settings.adyen_base_url
        
    def _get_headers(self) -> Dict[str, str]:
        return {
            "X-API-Key": self.api_key,
            "Content-Type": "application/json"
        }
    
    def create_payment(self, amount: int, currency: str, reference: str, 
                      return_url: str, payment_method: Dict[str, Any]) -> Dict[str, Any]:
        """Create a payment request"""
        url = f"{self.base_url}/payments"
        payload = {
            "amount": {
                "value": amount,
                "currency": currency
            },
            "reference": reference,
            "merchantAccount": self.merchant_account,
            "returnUrl": return_url,
            "paymentMethod": payment_method
        }
        
        response = requests.post(url, json=payload, headers=self._get_headers())
        response.raise_for_status()
        return response.json()
    
    def get_payment_methods(self, amount: int, currency: str, country_code: str = "US") -> Dict[str, Any]:
        """Get available payment methods"""
        url = f"{self.base_url}/paymentMethods"
        payload = {
            "merchantAccount": self.merchant_account,
            "countryCode": country_code,
            "amount": {
                "value": amount,
                "currency": currency
            }
        }
        
        response = requests.post(url, json=payload, headers=self._get_headers())
        response.raise_for_status()
        return response.json()
    
    def make_payment_details_call(self, details: Dict[str, Any]) -> Dict[str, Any]:
        """Submit additional payment details"""
        url = f"{self.base_url}/payments/details"
        
        response = requests.post(url, json=details, headers=self._get_headers())
        response.raise_for_status()
        return response.json()
    
    def create_session(self, amount: int, currency: str, reference: str, 
                      return_url: str, country_code: str = "US") -> Dict[str, Any]:
        """Create a payment session (for drop-in integration)"""
        url = f"{self.base_url}/sessions"
        payload = {
            "amount": {
                "value": amount,
                "currency": currency
            },
            "reference": reference,
            "merchantAccount": self.merchant_account,
            "returnUrl": return_url,
            "countryCode": country_code
        }
        
        response = requests.post(url, json=payload, headers=self._get_headers())
        response.raise_for_status()
        return response.json()
