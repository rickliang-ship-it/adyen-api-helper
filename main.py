from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
from adyen_client import AdyenClient

app = FastAPI(title="Adyen API Helper", version="1.0.0")
adyen = AdyenClient()

class PaymentRequest(BaseModel):
    amount: int
    currency: str
    reference: str
    return_url: str
    payment_method: Dict[str, Any]

class PaymentMethodsRequest(BaseModel):
    amount: int
    currency: str
    country_code: str = "US"

class PaymentDetailsRequest(BaseModel):
    details: Dict[str, Any]

class SessionRequest(BaseModel):
    amount: int
    currency: str
    reference: str
    return_url: str
    country_code: str = "US"

@app.get("/")
def root():
    return {
        "message": "Adyen API Helper",
        "endpoints": {
            "POST /payments": "Create a payment",
            "POST /payment-methods": "Get available payment methods",
            "POST /payment-details": "Submit additional payment details",
            "POST /sessions": "Create a payment session",
            "GET /health": "Health check"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/payments")
def create_payment(request: PaymentRequest):
    try:
        result = adyen.create_payment(
            amount=request.amount,
            currency=request.currency,
            reference=request.reference,
            return_url=request.return_url,
            payment_method=request.payment_method
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/payment-methods")
def get_payment_methods(request: PaymentMethodsRequest):
    try:
        result = adyen.get_payment_methods(
            amount=request.amount,
            currency=request.currency,
            country_code=request.country_code
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/payment-details")
def payment_details(request: PaymentDetailsRequest):
    try:
        result = adyen.make_payment_details_call(details=request.details)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/sessions")
def create_session(request: SessionRequest):
    try:
        result = adyen.create_session(
            amount=request.amount,
            currency=request.currency,
            reference=request.reference,
            return_url=request.return_url,
            country_code=request.country_code
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
