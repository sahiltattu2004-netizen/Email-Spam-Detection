from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .model import SpamModel
import os

app = FastAPI()
# Reload trigger verify model loaded

# Allow CORS for frontend interaction
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for simplicity in development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize model
try:
    model = SpamModel()
except Exception as e:
    print(f"Failed to initialize model: {e}")
    model = None

class EmailRequest(BaseModel):
    text: str

@app.post("/api/predict")
async def predict_spam(email: EmailRequest):
    if not model:
        raise HTTPException(status_code=500, detail="Model could not be loaded")
    
    try:
        result = model.predict(email.text)
        
        # Handle numpy types
        if hasattr(result, "item"):
            result = result.item()
            
        # Determine label based on result type
        is_spam = False
        label = str(result)
        
        if isinstance(result, (int, float, bool)):
            # Assuming 1 = Spam, 0 = Ham
            is_spam = bool(result)
            label = "Spam" if is_spam else "Not Spam"
        elif isinstance(result, str):
            is_spam = result.lower() == "spam"
            label = result.title()
            
        return {
            "prediction": label,
            "is_spam": is_spam,
            "raw_result": str(result)
        }
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"DEBUG: Error during prediction: {e}")
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@app.get("/")
def read_root():
    return {"status": "online", "message": "Email Spam Detection API is ready"}
