# utils/remita.py
import os
import json
import hashlib
import hmac
import requests
from dotenv import load_dotenv

load_dotenv()

REM_BASE_URL = os.getenv("REM_BASE_URL", "https://remitademo.net")
REM_MERCHANT_ID = os.getenv("REM_MERCHANT_ID", "")
REM_SERVICE_TYPE_ID = os.getenv("REM_SERVICE_TYPE_ID", "")
REM_API_KEY = os.getenv("REM_API_KEY", "")
REM_CALLBACK_URL = os.getenv("REM_CALLBACK_URL", "")

def generate_hash(merchantId: str, serviceTypeId: str, orderId: str, amount: str, api_key: str = REM_API_KEY) -> str:
    payload = f"{merchantId}{serviceTypeId}{orderId}{amount}{api_key}"
    return hashlib.sha512(payload.encode()).hexdigest()

def initiate_payment(order_id: str, amount: str, payer_name: str, payer_email: str) -> dict:
    """
    Initiate payment to Remita sandbox. Adjust to Remita product in production.
    """
    url = f"{REM_BASE_URL}/remita/exapp/api/v1/send/api/payment"
    body = {
        "merchantId": REM_MERCHANT_ID,
        "serviceTypeId": REM_SERVICE_TYPE_ID,
        "amount": amount,
        "orderId": order_id,
        "payerName": payer_name,
        "payerEmail": payer_email,
        "responseurl": REM_CALLBACK_URL
    }
    payload = json.dumps(body)
    signature = hmac.new(REM_API_KEY.encode(), payload.encode(), hashlib.sha512).hexdigest()
    headers = {"Content-Type": "application/json", "Authorization": signature}
    try:
        resp = requests.post(url, data=payload, headers=headers, timeout=30)
        return resp.json()
    except Exception as e:
        return {"status": "error", "error": str(e)}

def verify_callback_signature(raw_body: bytes, signature_header: str) -> bool:
    computed = hmac.new(REM_API_KEY.encode(), raw_body, hashlib.sha512).hexdigest()
    if not signature_header:
        return False
    return computed.lower() == signature_header.lower()
