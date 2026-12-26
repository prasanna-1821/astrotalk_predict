
from fastapi import FastAPI
import random
from datetime import datetime

app = FastAPI(title="AstroTalk API")

# Home page
@app.get("/")
def home():
    return {
        "message": "Welcome to AstroTalk Astrology Application"
    }

# Zodiac sign calculation
def get_zodiac(day, month):

    if (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Capricorn"

    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "Aquarius"

    elif (month == 2 and day >= 19) or (month == 3 and day <= 20):
        return "Pisces"

    elif (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "Aries"

    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "Taurus"

    elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
        return "Gemini"

    elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
        return "Cancer"

    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "Leo"

    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "Virgo"

    elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
        return "Libra"

    elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
        return "Scorpio"

    else:
        return "Sagittarius"


# Prediction API
@app.post("/predict")
def predict(data: dict):

    name = data.get("name", "").strip()
    dob = data.get("dob", "")

    if not name or not dob:
        return {"error": "Name and DOB are required"}

    try:
        birth = datetime.strptime(dob, "%Y-%m-%d")

        if birth.date() > datetime.today().date():
            return {"error": "Date of birth cannot be in the future"}

    except (ValueError, TypeError):
        return {"error": "Invalid date format. Use YYYY-MM-DD"}

    day = birth.day
    month = birth.month

    zodiac = get_zodiac(day, month)

    horoscope = random.choice([
        "Today brings positive opportunities.",
        "Focus on your career and future.",
        "Good things may come through hard work.",
        "Stay confident and positive.",
        "A happy moment may come your way.",
        "New opportunities may enter your life."
    ])

    lucky_number = random.randint(1, 99)

    lucky_color = random.choice([
        "Red", "Blue", "Green", "Yellow", "Purple"
    ])

    return {
        "name": name,
        "dob": dob,
        "zodiac": zodiac,
        "horoscope": horoscope,
        "lucky_number": lucky_number,
        "lucky_color": lucky_color
    }
