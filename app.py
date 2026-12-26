
import streamlit as st
import requests
from datetime import date

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AstroTalk",
    page_icon="🔮",
    layout="centered"
)

API_URL =  "https://astrotalk-predict-3.onrender.com"

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #24133f, #49245f);
    color: white;
}

.main .block-container {
    max-width: 850px;
    padding-top: 2rem;
}

h1 {
    color: white;
    text-align: center;
    font-size: 42px;
    font-weight: bold;
}

h2 {
    color: white;
}

p, label {
    color: white !important;
}

.stTextInput input,
.stDateInput input {
    background-color: #f0f3ff;
    color: #24133f;
    border-radius: 9px;
}

.stButton button {
    background: linear-gradient(90deg, #ffd700, #ffb700);
    color: #24133f;
    border: none;
    border-radius: 10px;
    padding: 12px 22px;
    font-weight: bold;
}

.stButton button:hover {
    background: #ffdf33;
    color: #24133f;
    border: none;
}

.result-box {
    background: rgba(255,255,255,0.12);
    padding: 18px;
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.3);
    margin-top: 15px;
}

.result-title {
    color: #ffd700;
    font-size: 22px;
    font-weight: bold;
}

.footer {
    text-align: center;
    color: #c9b8d8;
    margin-top: 45px;
    border-top: 1px solid #bba8cb;
    padding-top: 20px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- MAIN TITLE ----------------

st.markdown(
    "<h1>🔮 AstroTalk</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h2>✨ Discover Your Stars</h2>",
    unsafe_allow_html=True
)

st.write(
    "Welcome to AstroTalk! Enter your details to discover your zodiac sign and horoscope."
)


# ---------------- USER INPUT ----------------

name = st.text_input(
    "👤 Enter Your Name",
    placeholder="Enter your name"
)

dob = st.date_input(
    "🗓️ Select Your Date of Birth",
    value=date(2004, 4, 21),
    min_value=date(1900, 1, 1),
    max_value=date.today(),
    format="YYYY/MM/DD"
)


# ---------------- PREDICTION BUTTON ----------------

if st.button("🔮 Get My Prediction", use_container_width=False):

    if not name.strip():
        st.warning("Please enter your name.")

    elif dob > date.today():
        st.warning("Date of birth cannot be in the future.")

    else:

        payload = {
            "name": name.strip(),
            "dob": dob.strftime("%Y-%m-%d")
        }

        try:
            with st.spinner("✨ Discovering your stars..."):

                response = requests.post(
                    API_URL,
                    json=payload,
                    timeout=15
                )

                response.raise_for_status()
                result = response.json()

            if result.get("success"):

                st.success("Your prediction is ready!")

                st.markdown(
                    f"""
                    <div class="result-box">
                        <div class="result-title">
                            ✨ Hello, {result['name']}!
                        </div>
                        <h3>♈ Zodiac Sign: {result['zodiac']}</h3>
                        <p><b>📅 Date of Birth:</b> {result['date_of_birth']}</p>
                        <p><b>🔮 Horoscope:</b> {result['horoscope']}</p>
                        <p><b>🍀 Lucky Number:</b> {result['lucky_number']}</p>
                        <p><b>🎨 Lucky Colour:</b> {result['lucky_colour']}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:
                st.error(result.get("detail", "Prediction could not be generated."))

        except requests.exceptions.ConnectionError:
            st.error(
                "Backend is not running. Please start FastAPI on port 8000."
            )

        except requests.exceptions.Timeout:
            st.error("Server took too long to respond. Please try again.")

        except requests.exceptions.HTTPError as e:
            try:
                error_message = response.json().get("detail", str(e))
            except ValueError:
                error_message = str(e)

            st.error(f"Server Error: {response.status_code} - {error_message}")

        except requests.exceptions.RequestException as e:
            st.error(f"Request Error: {e}")

        except (KeyError, ValueError):
            st.error("Invalid response received from the backend.")


# ---------------- FOOTER ----------------

st.markdown(
    """
    <div class="footer">
        🔮 AstroTalk | Astrology Prediction System
    </div>
    """,
    unsafe_allow_html=True
)

