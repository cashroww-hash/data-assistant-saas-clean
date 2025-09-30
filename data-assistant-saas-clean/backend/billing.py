import os
import stripe
from fastapi import APIRouter, Request
from .db import update_user_subscription

router = APIRouter()

# Load keys from environment variables
stripe.api_key = os.getenv("STRIPE_SECRET_KEY")
endpoint_secret = os.getenv("STRIPE_WEBHOOK_SECRET")

@router.post("/create-checkout-session")
async def create_checkout_session(user_id: str):
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        mode='subscription',
        line_items=[{
            'price': os.getenv("STRIPE_PRICE_ID"),
            'quantity': 1,
        }],
        success_url=f"{os.getenv('FRONTEND_URL')}/success?user_id={user_id}",
        cancel_url=f"{os.getenv('FRONTEND_URL')}/cancel",
    )
    return {"id": session.id}

@router.post("/webhook")
async def stripe_webhook(request: Request):
    payload = await request.body()
    sig = request.headers.get("stripe-signature")
    try:
        event = stripe.Webhook.construct_event(payload, sig, endpoint_secret)
    except Exception:
        return {"error": "Invalid webhook"}

    if event["type"] == "customer.subscription.updated":
        sub = event["data"]["object"]
        user_id = sub["metadata"].get("user_id")
        status = sub["status"]
        update_user_subscription(user_id, status)

    return {"status": "success"}
