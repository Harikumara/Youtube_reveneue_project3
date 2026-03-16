import streamlit as st
import pickle
import pandas as pd

# Load trained model
model = pickle.load(open("model/revenue_model.pkl", "rb"))

st.title("YouTube Ad Revenue Predictor")

st.write("Enter the video statistics to estimate ad revenue.")

# Numerical Inputs
views = st.number_input("Views", min_value=0)
likes = st.number_input("Likes", min_value=0)
comments = st.number_input("Comments", min_value=0)
watch_time = st.number_input("Watch Time (minutes)", min_value=0)
video_length = st.number_input("Video Length (minutes)", min_value=0)
subscribers = st.number_input("Subscribers", min_value=0)

# Date Inputs
month = st.number_input("Month", min_value=1, max_value=12)
day = st.number_input("Day", min_value=1, max_value=31)

# Categorical Inputs
category = st.selectbox("Category", ["Music", "Gaming", "Education", "Entertainment"])
device = st.selectbox("Device", ["Mobile", "Desktop", "Tablet", "TV"])
country = st.selectbox("Country", ["US", "IN", "UK", "CA"])

# Feature Engineering
engagement_rate = (likes + comments) / views if views > 0 else 0

# Create dataframe for prediction
data = pd.DataFrame({
    "views":[views],
    "likes":[likes],
    "comments":[comments],
    "watch_time_minutes":[watch_time],
    "video_length_minutes":[video_length],
    "subscribers":[subscribers],
    "engagement_rate":[engagement_rate],
    "month":[month],
    "day":[day],
    "category":[category],
    "device":[device],
    "country":[country]
})

# Prediction button
if st.button("Predict Revenue"):
    prediction = model.predict(data)
    st.success(f"Estimated Ad Revenue: ${prediction[0]:.2f}")