
from fastapi import FastAPI, Body, HTTPException
from datetime import datetime, date
from typing import Any
import random

app = FastAPI(
    title="AstroTalk API",
    description="Astrology Prediction System",
    version="1.0.0"
)

# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to AstroTalk API",
        "status": "Running",
        "docs": "/docs"
    }


# Health check API
@app.get("/health")
def health():
    return {"status": "Backend is working successfully"}


# Zodiac sign calculation
def get_zodiac(day, month):

    birth = (month, day)

    zodiac_dates = [
        ((1, 19), "Capricorn"),
        ((2, 18), "Aquarius"),
        ((3, 20), "Pisces"),
        ((4, 19), "Aries"),
        ((5, 20), "Taurus"),
        ((6, 20), "Gemini"),
        ((7, 22), "Cancer"),
        ((8, 22), "Leo"),
        ((9, 22), "Virgo"),
        ((10, 22), "Libra"),
        ((11, 21), "Scorpio"),
        ((12, 21), "Sagittarius"),
        ((12, 31), "Capricorn")
    ]

    for cutoff, sign in zodiac_dates:
        if birth <= cutoff:
            return sign

    return "Capricorn"


# Horoscope messages
horoscopes = {
    "Aries": "Today is a good day to start something new. Stay confident.",
    "Taurus": "Focus on your goals. Patience will bring positive results.",
    "Gemini": "Communication may bring new opportunities today.",
    "Cancer": "Spend time with family and maintain a positive attitude.",
    "Leo": "Your confidence can help you achieve your goals.",
    "Virgo": "Stay organized and focus on your important tasks.",
    "Libra": "Maintain balance in your personal and professional life.",
    "Scorpio": "Trust yourself and make thoughtful decisions.",
    "Sagittarius": "A good day to learn something new and explore ideas.",
    "Capricorn": "Hard work and dedication can help you move forward.",
    "Aquarius": "Think creatively and welcome new opportunities.",
    "Pisces": "Take time to relax and follow your interests."
}


# Prediction API
@app.post("/predict")
def predict(data: Any = Body(default=None)):

    # Check request data
    if not isinstance(data, dict):
        raise HTTPException(
            status_code=400,
            detail="Please send name and dob as JSON data."
        )

    name = data.get("name")
    dob = data.get("dob")

    # Name validation
    if not isinstance(name, str) or not name.strip():
        raise HTTPException(
            status_code=400,
            detail="Please enter a valid name."
        )

    # Date validation
    if not isinstance(dob, str) or not dob.strip():
        raise HTTPException(
            status_code=400,
            detail="Please enter your date of birth."
        )

    try:
        birth_date = datetime.strptime(
            dob.strip(), "%Y-%m-%d"
        ).date()

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Date format must be YYYY-MM-DD."
        )

    # Future date validation
    if birth_date > date.today():
        raise HTTPException(
            status_code=400,
            detail="Date of birth cannot be in the future."
        )

    # Calculate zodiac sign
    zodiac = get_zodiac(
        birth_date.day,
        birth_date.month
    )

    # Get horoscope
    horoscope = horoscopes[zodiac]

    # Lucky details (demo values)
    lucky_number = random.randint(1, 9)

    lucky_colour = random.choice([
        "Purple",
        "Blue",
        "Pink",
        "Gold",
        "Green",
        "Red"
    ])

    # Final response
    return {
        "success": True,
        "name": name.strip().title(),
        "date_of_birth": birth_date.strftime("%Y-%m-%d"),
        "zodiac": zodiac,
        "horoscope": horoscope,
        "lucky_number": lucky_number,
        "lucky_colour": lucky_colour
    }


# Get all zodiac signs
@app.get("/zodiac")
def all_zodiac():

    return {
        "zodiac_signs": [
            "Aries",
            "Taurus",
            "Gemini",
            "Cancer",
            "Leo",
            "Virgo",
            "Libra",
            "Scorpio",
            "Sagittarius",
            "Capricorn",
            "Aquarius",
            "Pisces"
        ]
    }


