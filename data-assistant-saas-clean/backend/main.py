from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from . import auth, billing, db

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

db.init_db()

class UserLogin(BaseModel):
    email: str
    password: str

@app.post("/login")
def login(user: UserLogin):
    # For MVP: just match demo login
    if user.email == "demo@agency.com" and user.password == "password123":
        token = auth.create_token("demo_user")
        return {"token": token}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")

# Stripe routes
app.include_router(billing.router, prefix="/billing")
