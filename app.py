
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="AstroTalk",
    page_icon="🔮",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #160d35, #563078);
    color: white;
}

h1 {
    color: #FFD700;
    text-align: center;
}

h2, h3, p, label {
    color: white !important;
}

.stButton button {
    background-color: #FFD700;
    color: #160d35;
    border-radius: 10px;
    font-weight: bold;
    width: 100%;
}

</style>
""", unsafe_allow_html=True)

# Title
st.title("🔮 AstroTalk")
st.subheader("✨ Discover Your Stars")

st.write(
    "Welcome to AstroTalk! Enter your details "
    "to discover your zodiac sign and horoscope."
)

# Backend API URL
API_URL = "https://astrotalk-predict.onrender.com"

# User details
name = st.text_input("👤 Enter Your Name")

dob = st.date_input(
    "📅 Select Your Date of Birth"
)

# Prediction button
if st.button("🔮 Get My Prediction"):

    if not name.strip():
        st.warning("Please enter your name.")

    else:
        data = {
            "name": name,
            "dob": dob.strftime("%Y-%m-%d")
        }

        try:
            response = requests.post(
                API_URL,
                json=data,
                timeout=10
            )

            result = response.json()

            if response.status_code == 200:

                if "error" in result:
                    st.error(result["error"])

                else:
                    st.success("✨ Your Astrology Report")

                    st.markdown("---")

                    st.subheader(
                        "Hello, " + result["name"] + "!"
                    )

                    st.info(
                        "🌟 Zodiac Sign: " +
                        result["zodiac"]
                    )

                    st.write("### 🔮 Horoscope")
                    st.write(result["horoscope"])

                    col1, col2 = st.columns(2)

                    with col1:
                        st.metric(
                            "🍀 Lucky Number",
                            result["lucky_number"]
                        )

                    with col2:
                        st.metric(
                            "🎨 Lucky Colour",
                            result["lucky_color"]
                        )

            else:
                st.error(
                    "Server Error: " +
                    str(response.status_code)
                )

        except requests.exceptions.ConnectionError:
            st.error(
                "Backend is not running. "
                "Please start FastAPI first."
            )

        except requests.exceptions.RequestException as e:
            st.error(f"Request Error: {e}")

# Footer
st.markdown("---")
st.caption("🔮 AstroTalk | Astrology Prediction System")
