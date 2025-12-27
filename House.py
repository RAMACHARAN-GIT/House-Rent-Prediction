import streamlit as st
import joblib
import pandas as pd

# Load trained model
model = joblib.load('logreg.pkl')

st.title('HOUSE RENT PREDICTION')
st.markdown('Enter details: house_type, bathrooms, area_rate, beds, area')
st.divider()

house_type = st.number_input('House Type', min_value=0, value=0)
bathrooms = st.number_input('Bathrooms', min_value=0, value=0)
area_rate = st.number_input('Area Rate', min_value=0, value=0)
beds = st.number_input('Beds', min_value=0, value=0)
area = st.number_input('Area (sqft)', min_value=0, value=0)

if st.button("Predict Rent"):
    input_data = pd.DataFrame({
        "bathrooms": [bathrooms],
        "area_rate": [area_rate],
        "beds": [beds],
        "area": [area],
        "house_type": [house_type]
    })

    rent_prediction = model.predict(input_data)[0]

    st.subheader(f"Predicted Rent: ₹ {int(rent_prediction)}")

## To get output run (streamlit run House.py) in terminal