# 📊 DataInsight AI (SaaS Version with Env Variables)

This project has:
- ✅ Login & Authentication
- ✅ Stripe Subscription Billing
- ✅ Streamlit Frontend
- ✅ FastAPI Backend
- ✅ Environment variable support (no hardcoded keys)

## 🚀 Run Locally

1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```

2. Set environment variables:
   ```bash
   export OPENAI_API_KEY="your_openai_api_key"
   export STRIPE_SECRET_KEY="your_stripe_secret_key"
   export STRIPE_WEBHOOK_SECRET="your_stripe_webhook_secret"
   export STRIPE_PRICE_ID="your_stripe_price_id"
   export FRONTEND_URL="http://localhost:8501"
   export BACKEND_URL="http://localhost:8000"
   ```

3. Run backend:
   ```bash
   uvicorn backend.main:app --reload --port 8000
   ```

4. Run frontend:
   ```bash
   streamlit run frontend/app.py
   ```

## 🌍 Deploy

- **Backend** → [Render](https://render.com)  
  - Build Command: `pip install -r requirements.txt`  
  - Start Command: `uvicorn backend.main:app --host 0.0.0.0 --port 10000`  

- **Frontend** → [Streamlit Cloud](https://streamlit.io/cloud)  
- Add all required env vars in Render/Streamlit secrets.
