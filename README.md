# 🏨 Hotel Booking Cancellation Prediction

A Machine Learning project that predicts whether a hotel booking is likely to be cancelled based on customer and booking details.

This project includes data analysis, data preprocessing, machine learning model training, and an interactive web application developed using Streamlit.

## 🚀 Live Demo

**Try the deployed application here:**

[**Hotel Booking Cancellation Predictor – Open App**](https://hotel-booking-cancellation-predictor-lavanya.streamlit.app/)

## 📌 Project Overview

Hotel booking cancellations can affect hotel revenue, room availability, and business planning.

This project uses historical hotel booking data to build a Machine Learning classification model that predicts the likelihood of booking cancellation.

Users can enter booking details through an interactive web application and receive a cancellation prediction.

## 🎯 Problem Statement

To develop a Machine Learning classification model that predicts whether a hotel booking will be cancelled or not based on customer information and booking-related features.

## 🎯 Project Objectives

- Analyze historical hotel booking data.
- Identify patterns and factors associated with booking cancellations.
- Clean and preprocess the dataset.
- Perform Exploratory Data Analysis (EDA).
- Train and evaluate Machine Learning classification models.
- Select the best-performing model.
- Develop an interactive prediction application.
- Deploy the application using Streamlit Community Cloud.

## 📊 Dataset Information

- **Dataset:** Hotel Booking Dataset
- **Source:** Kaggle
- **Target Variable:** `is_canceled`
- **Final Dataset Shape:** 87,389 rows × 31 columns
- **Non-cancelled bookings:** 72.51%
- **Cancelled bookings:** 27.49%

The target variable represents the booking cancellation status:

- `0` – Not Cancelled
- `1` – Cancelled

## 🔍 Exploratory Data Analysis (EDA)

The following analysis was performed:

- Dataset structure and statistical summary.
- Missing value analysis.
- Duplicate record identification and removal.
- Booking cancellation distribution.
- Numerical and categorical feature analysis.
- Data visualization using Matplotlib and Seaborn.

## ⚙️ Data Preprocessing

The following preprocessing steps were performed:

- Handling missing values.
- Removing duplicate records.
- Separating input features and target variable.
- Encoding categorical variables.
- Scaling numerical features.
- Splitting the dataset into training and testing sets.

**Dataset after preprocessing:**

- **Training data:** 69,911 records
- **Testing data:** 17,478 records
- **Features after encoding:** 248

## 🤖 Machine Learning Models

The following classification algorithms were implemented:

1. Logistic Regression
2. Random Forest Classifier

**Final Selected Model:** Random Forest Classifier

The trained model and preprocessing object were saved using Joblib for reuse in the Streamlit application.

**Saved Model Files:**

- `hotel_cancellation_model.pkl`
- `hotel_preprocessor.pkl`

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12.10 | Programming language |
| NumPy | Numerical operations |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning and preprocessing |
| Joblib | Model serialization |
| Streamlit | Web application development |
| Jupyter Notebook | Model development and analysis |

## 🌐 Application Features

- Interactive hotel booking input form.
- Hotel type selection.
- Booking and arrival details.
- Guest and stay information.
- Additional booking-related details.
- Real-time booking cancellation prediction.
- User-friendly interface.

## 📸 Application Screenshots

### 1. Home Page

![Home Page](screenshots/home-page.png.png)

### 2. Booking Input Form

![Booking Input](screenshots/booking-input.png.png)

### 3. Prediction Result

![Prediction Result](screenshots/prediction-result.png.png)

## 📁 Project Structure

```text
Hotel-Booking-Cancellation-Prediction/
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
├── README.md
└── .gitignore
```

## 💻 How to Run the Project Locally

### 1. Clone the Repository

```bash
git clone https://github.com/LavanyaPodalakuru/Hotel-Booking-Cancellation-Prediction.git
```

### 2. Navigate to the Project Folder

```bash
cd Hotel-Booking-Cancellation-Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 📈 Future Improvements

- Experiment with additional Machine Learning algorithms.
- Improve model performance through hyperparameter tuning.
- Add more interactive data visualizations.
- Enhance prediction explanations.
- Improve the user interface.
- Explore additional features for better prediction performance.

## 👩‍💻 Developed By

**Podalakuru Lavanya**

B.Tech – Computer Science and Engineering (AI & ML)

## 🔗 Project Links

- **GitHub Repository:** [View Source Code](https://github.com/LavanyaPodalakuru/Hotel-Booking-Cancellation-Prediction)
- **Live Application:** [Try the Prediction App](https://hotel-booking-cancellation-predictor-lavanya.streamlit.app/)
