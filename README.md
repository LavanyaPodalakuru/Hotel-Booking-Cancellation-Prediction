# Hotel Booking Cancellation Prediction

## Project Overview

This project uses Machine Learning to predict whether a hotel booking will be cancelled or not.

The model analyzes booking details such as lead time, hotel type, customer type, deposit type and previous booking information to predict cancellation.

## Problem Statement

To build a Machine Learning classification model that predicts hotel booking cancellations based on customer and booking details.

## Technologies Used

- Python 3.12.10
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook

## Machine Learning Models

- Logistic Regression
- Random Forest Classifier

**Final Selected Model:** Random Forest Classifier

## Project Structure

```text
Hotel_Booking_cancellation/
│
├── data/
│   └── hotel_bookings.csv
│
├── notebooks/
│   └── Hotel_Booking_Cancellation_Prediction.ipynb
│
├── app.py
├── hotel_cancellation_model.pkl
├── hotel_preprocessor.pkl
├── requirements.txt
└── README.md
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd Hotel_Booking_cancellation
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit Application

```bash
streamlit run app.py
```

## Output

The application accepts hotel booking details and predicts whether the booking is likely to be cancelled or not.

## Project Type

Machine Learning – Binary Classification

**Target Variable:** `is_canceled`

- 0 – Not Cancelled
- 1 – Cancelled