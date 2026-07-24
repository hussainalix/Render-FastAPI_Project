from fastapi import FastAPI
from pydantic import BaseModel

# =============================================================================
# PHASE 1: APPLICATION & SECURITY GUARD INITIALIZATION
# =============================================================================

# KYUN: Pure project ka main gateway active karne ke liye
app = FastAPI()

# 🛡️ THE PYDANTIC VALIDATION LAYER (Data Verification Engine)
# KAB: Jab bhi client (Streamlit/Frontend) se POST request ke zariye data receive karna ho.
# KYUN: Taake agar user galti se 'age' mein text bhej de, toh FastAPI backend code ko crash kiye 
# bina user ko automatic error return kar de. Yeh hamare ML model ko secure rakhta hai.
class CustomerData(BaseModel):
    age: int               # User ki umar integer (pure number) honi chahiye
    salary: float          # User ki salary float (decimal number) ho sakti hai
    card_type: str         # Card ka naam hamesha text string hona chahiye

# =============================================================================
# PHASE 2: GET ENDPOINT (The Read Gate)
# =============================================================================

@app.get("/")
def home():
    # KYUN: Server ka status check karne ke liye standard message
    return {"status": "Success", "message": "Bhai, aapka back-end server successfully chal gaya ha!"}

# =============================================================================
# PHASE 3: POST ENDPOINT (The AI Prediction Engine)
# =============================================================================

# KAB: Jab client data server ki taraf bhej raha ho computational processing ke liye.
# KYUN: GET request heavy values ya dictionaries safely carry nahi kar sakti, isliye POST lazmi hai.
@app.post("/predict-churn")
def predict(data: CustomerData):
    """
    Yeh function incoming JSON data ko check karta hai aur uspar
    hamari Machine Learning/Prediction logic execute karta hai.
    """
    # KAB: Pydantic model se verified data utha kar normal variables mein unpack karna
    user_age = data.age
    user_salary = data.salary
    user_card = data.card_type
    
    # 🧠 MACHINE LEARNING/LOGIC SIMULATION ZONE
    # KYUN: Real-world mein yahan hamara trained model (model.predict) chalta hai.
    # Filhaal humne logic banayi hai ke agar age 40 se zyada ho aur salary 40,000 se kam,
    # toh bank chhorne ka risk zyada hai.
    if user_age > 40 and user_salary < 40000:
        prediction = "High Risk of Churn ❌"
    else:
        prediction = "Low Risk / Loyal Customer ✅"
        
    # KYUN: Final processing ke baad response ko automatically JSON format mein client ko wapas bhejna
    return {
        "status": "Processed Successfully",
        "verified_input": {
            "age": user_age, 
            "salary": user_salary,
            "card": user_card
        },
        "ai_prediction": prediction
    }