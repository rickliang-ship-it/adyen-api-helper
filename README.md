# Adyen API Helper

A simple REST API wrapper for making Adyen Payments API requests easily.

## Setup

### 1. Get Adyen API Credentials

You need to obtain your Adyen API credentials:

1. **Sign up for Adyen Test Account:**
   - Go to https://www.adyen.com/signup
   - Create a test account (free for testing)

2. **Get Your API Key:**
   - Log in to your Adyen Customer Area (https://ca-test.adyen.com)
   - Navigate to: Developers → API credentials
   - Create a new API credential or use an existing one
   - Generate and copy the API key

3. **Get Your Merchant Account:**
   - In the Customer Area, go to Account → Merchant accounts
   - Copy your merchant account name (e.g., "YourCompanyECOM")

### 2. Install Dependencies

```bash
cd adyen-api-helper
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and add your credentials:
```
ADYEN_API_KEY=your_actual_api_key_here
ADYEN_MERCHANT_ACCOUNT=YourMerchantAccountECOM
ADYEN_ENVIRONMENT=test
```

### 4. Run the Server

```bash
python3 main.py
```

The API will be available at `http://localhost:8000`

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Example Requests

### Get Available Payment Methods

```bash
curl -X POST http://localhost:8000/payment-methods \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "currency": "USD",
    "country_code": "US"
  }'
```

### Create a Payment Session

```bash
curl -X POST http://localhost:8000/sessions \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "currency": "USD",
    "reference": "TEST-ORDER-123",
    "return_url": "https://your-website.com/checkout/complete",
    "country_code": "US"
  }'
```

### Create a Payment (Card)

```bash
curl -X POST http://localhost:8000/payments \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "currency": "USD",
    "reference": "TEST-PAYMENT-001",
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
```

## Notes

- Amount is in minor units (e.g., 1000 = $10.00 for USD)
- Use test card numbers from: https://docs.adyen.com/development-resources/testing/test-card-numbers
- Switch to `ADYEN_ENVIRONMENT=live` for production (requires live credentials)

## Security

- Never commit your `.env` file
- Keep your API keys secure
- Use environment-specific credentials
- For production, implement proper authentication on your wrapper API
