from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .models.database import SessionLocal, init_db, Property, UserQuery

from .services.nlp_service import chat_service
from .services.rec_service import rec_service
from .services.forecast_service import forecast_service

app = FastAPI(title="TronFuture AI Smart API")

# Initialize database on startup
@app.on_event("startup")
def startup_event():
    init_db()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Welcome to TronFuture AI Smart Portfolio API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/ai/chat")
async def chat_with_assistant(query: str, db: Session = Depends(get_db)):
    response = await chat_service.get_response(query)
    # Log query to DB
    new_query = UserQuery(query_text=query, response_text=response)
    db.add(new_query)
    db.commit()
    return {"response": response}

@app.get("/ai/recommendations")
def get_recommendations(pref1: int, pref2: int, pref3: int):
    # Example prefs: 1, 0, 1
    user_prefs = [pref1, pref2, pref3]
    recommendations = rec_service.get_recommendations(user_prefs)
    return {"recommendations": recommendations}

@app.get("/ai/forecast")
def get_price_forecast():
    forecast = forecast_service.predict_next_month()
    return {"forecast": forecast}
