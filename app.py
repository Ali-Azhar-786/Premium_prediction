import streamlit as st
import requests
from main import app

API_URL = "http://127.0.0.1:8000/predict" 

st.title("Insurance Premium Category Predictor")
st.markdown("Enter your details below:")

# Input fields
age = st.number_input("Age", min_value=1, max_value=119, value=30)
weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0)
height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.7)
income_lpa = st.number_input("Annual Income (LPA)", min_value=0.1, value=10.0)
smoker = st.selectbox("Are you a smoker?", options=[True, False])
city = st.text_input("City", value="Mumbai")
occupation = st.selectbox(
    "Occupation",
    ['retired', 'freelancer', 'student', 'government_job', 'business_owner', 'unemployed', 'private_job']
)

if st.button("Predict Premium Category"):
    input_data = {
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker,
        "city": city,
        "occupation": occupation
    }

    with st.spinner("Predicting..."):
        try:
            response = requests.post(API_URL, json=input_data, timeout=10)
            response.raise_for_status()  # Raises error for bad status codes

            result = response.json()

            # Only show raw response in case of unexpected format (debug only)
            if "predicted_category" not in result:
                st.write("Raw API Response (debug):", result)
                st.error("Unexpected response format from API")
                

            # Normal success case - show only clean output
            st.success(f"Predicted Insurance Premium Category: **{result['predicted_category']}**")
            st.write("🔍 Confidence:", f"{result['confidence']:.2%}")  # Nicer percentage format
            st.write("📊 Class Probabilities:")
            st.json(result["class_probabilities"])

        except requests.exceptions.HTTPError as http_err:
            st.error(f"API returned an error: {http_err}")
            st.write("Response:", response.text if 'response' in locals() else "No response")
        except requests.exceptions.ConnectionError:
            st.error("❌ Could not connect to FastAPI server. Make sure it's running on http://127.0.0.1:8000")
        except requests.exceptions.Timeout:
            st.error("Request timed out – server might be slow")
        except Exception as e:
            st.error(f"Unexpected error: {str(e)}")


# if __name__ == '__main__':
#     app.run(host="0.0.0.0", debug=True)