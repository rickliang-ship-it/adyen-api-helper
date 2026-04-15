#!/bin/bash

# Example API requests for Adyen API Helper

BASE_URL="http://localhost:8000"

echo "=== Health Check ==="
curl -X GET $BASE_URL/health
echo -e "\n"

echo "=== Get Payment Methods ==="
curl -X POST $BASE_URL/payment-methods \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "currency": "USD",
    "country_code": "US"
  }'
echo -e "\n"

echo "=== Create Payment Session ==="
curl -X POST $BASE_URL/sessions \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 2500,
    "currency": "USD",
    "reference": "SESSION-'$(date +%s)'",
    "return_url": "https://your-website.com/checkout/complete",
    "country_code": "US"
  }'
echo -e "\n"

echo "=== Create Test Card Payment ==="
curl -X POST $BASE_URL/payments \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "currency": "USD",
    "reference": "PAYMENT-'$(date +%s)'",
    "return_url": "https://your-website.com/return",
    "payment_method": {
      "type": "scheme",
      "number": "4111111111111111",
      "expiryMonth": "03",
      "expiryYear": "2030",
      "holderName": "Test User",
      "cvc": "737"
    }
  }'
echo -e "\n"
