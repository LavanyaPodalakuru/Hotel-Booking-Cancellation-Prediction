

import streamlit as st
import pandas as pd
import joblib

# --------------------------------------------------
# 1. Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Hotel Booking Cancellation Prediction",
    page_icon="🏨",
    layout="wide"
)

# --------------------------------------------------
# 2. Custom Styling
# --------------------------------------------------

st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}

h1 {
    color: #17365D;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #555555;
    font-size: 17px;
}

div.stButton > button {
    background-color: #17365D;
    color: white;
    border-radius: 8px;
    height: 45px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# 3. Load Model and Dataset
# --------------------------------------------------

model = joblib.load("hotel_cancellation_model.pkl")
preprocessor = joblib.load("hotel_preprocessor.pkl")

df = pd.read_csv("data/hotel_bookings.csv")

# --------------------------------------------------
# 4. Application Title
# --------------------------------------------------

st.title("🏨 Hotel Booking Cancellation Prediction")

st.markdown(
    '<p class="subtitle">A Machine Learning Application '
    'to Predict Hotel Booking Cancellations</p>',
    unsafe_allow_html=True
)

st.divider()

st.info(
    "Enter the hotel booking details below to predict "
    "whether the booking will be cancelled."
)

# --------------------------------------------------
# 5. Feature Names
# --------------------------------------------------

numerical_features = [
    'lead_time', 'arrival_date_year', 'arrival_date_week_number',
    'arrival_date_day_of_month', 'stays_in_weekend_nights',
    'stays_in_week_nights', 'adults', 'children', 'babies',
    'is_repeated_guest', 'previous_cancellations',
    'previous_bookings_not_canceled', 'booking_changes',
    'agent', 'days_in_waiting_list', 'adr',
    'required_car_parking_spaces', 'total_of_special_requests'
]

categorical_features = [
    'hotel', 'arrival_date_month', 'meal', 'country',
    'market_segment', 'distribution_channel',
    'reserved_room_type', 'assigned_room_type',
    'deposit_type', 'customer_type'
]

feature_columns = [
    'hotel', 'lead_time', 'arrival_date_year', 'arrival_date_month',
    'arrival_date_week_number', 'arrival_date_day_of_month',
    'stays_in_weekend_nights', 'stays_in_week_nights',
    'adults', 'children', 'babies', 'meal', 'country',
    'market_segment', 'distribution_channel', 'is_repeated_guest',
    'previous_cancellations', 'previous_bookings_not_canceled',
    'reserved_room_type', 'assigned_room_type', 'booking_changes',
    'deposit_type', 'agent', 'days_in_waiting_list', 'customer_type',
    'adr', 'required_car_parking_spaces', 'total_of_special_requests'
]

# --------------------------------------------------
# 6. Booking Details Form
# --------------------------------------------------

st.subheader("📋 Enter Booking Details")

input_data = {}

with st.form("booking_form"):

    st.markdown("#### Booking Information")

    col1, col2 = st.columns(2)

    for i, feature in enumerate(feature_columns):

        current_col = col1 if i % 2 == 0 else col2

        with current_col:

            if feature in numerical_features:

                default_value = df[feature].median()

                if pd.isna(default_value):
                    default_value = 0

                input_data[feature] = st.number_input(
                    feature.replace('_', ' ').title(),
                    value=float(default_value),
                    min_value=0.0
                )

            else:

                options = sorted(
                    df[feature].dropna().astype(str).unique().tolist()
                )

                if feature == 'country':
                    options = sorted(set(options + ['Unknown']))

                input_data[feature] = st.selectbox(
                    feature.replace('_', ' ').title(),
                    options
                )

    st.divider()

    submit = st.form_submit_button(
        "🔍 Predict Cancellation",
        use_container_width=True
    )

# --------------------------------------------------
# 7. Prediction
# --------------------------------------------------

if submit:

    input_df = pd.DataFrame(
        [input_data],
        columns=feature_columns
    )

    processed_data = preprocessor.transform(input_df)

    prediction = model.predict(processed_data)

    st.divider()

    st.subheader("📊 Prediction Result")

    if prediction[0] == 1:

        st.error(
            "⚠️ This booking is likely to be CANCELLED."
        )

    else:

        st.success(
            "✅ This booking is likely NOT to be CANCELLED."
        )

    st.caption(
        "Prediction generated using the trained Random Forest model."
    )

# --------------------------------------------------
# 8. Footer
# --------------------------------------------------

st.divider()

st.markdown(
    "<p style='text-align:center; color:gray;'>"
    "Hotel Booking Cancellation Prediction | "
    "Machine Learning Project"
    "</p>",
    unsafe_allow_html=True
)
