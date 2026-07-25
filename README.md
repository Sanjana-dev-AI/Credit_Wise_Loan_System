# CreditWise AI - Loan Approval Prediction System

CreditWise AI is an interactive machine learning web app built with Streamlit that predicts whether a loan applicant is likely to be approved based on historical loan data. The system combines data preprocessing, a trained machine learning model, and a clean user interface to make loan evaluation simple and understandable.

![CreditWise AI Interface](assets/creditwise-screenshot.png)

## 🌟 Features

- Predicts loan approval status using a trained ML model
- Provides a modern and user-friendly Streamlit interface
- Accepts important applicant details such as income, loan amount, credit history, and more
- Offers instant predictions for quick decision support
- Designed for educational, demo, and prototyping purposes

## 🧠 Project Overview

This project demonstrates a complete end-to-end workflow for a loan approval prediction system:

1. Load and preprocess the loan dataset
2. Train a classification model
3. Save the trained model and scaler
4. Deploy a web application for live predictions

## 🛠️ Tech Stack

- Python
- Streamlit
- Pandas
- Joblib
- Scikit-learn

## 📂 Files Included

- app.py - Main Streamlit application
- loan_approval_data.csv - Dataset used for training
- loan_model.pkl - Trained loan prediction model
- scaler.pkl - Scaler used for preprocessing
- CreditWise.ipynb - Notebook for model development and experimentation

## ▶️ How to Run

1. Clone the repository
   ```bash
   git clone https://github.com/sanjana012s/Credit_Wise_Lone_System.git
   cd Credit_Wise_Lone_System
   ```

2. Install the required packages
   ```bash
   pip install streamlit pandas joblib scikit-learn
   ```

3. Launch the app
   ```bash
   streamlit run app.py
   ```

## 📸 Screenshot

The app interface is shown below:

![CreditWise UI](assets/creditwise-screenshot.png)

## 🧪 Example Use Case

A bank or lending platform can use this system as a quick decision-support tool to estimate whether a loan application should be approved based on historical patterns.

## 🤝 Contribution

Contributions are welcome. If you would like to improve the model, improve the UI, or add more features, feel free to open a pull request.

## 📜 License

This project is intended for educational and demonstration purposes.
