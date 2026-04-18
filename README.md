# 🔧 Predictive Maintenance ML API (XGBoost + Flask)

## 📌 Overview
This project is an end-to-end Machine Learning system for Predictive Maintenance using XGBoost. It predicts machine failure based on sensor and operational data. The trained model is deployed using a Flask API for real-time predictions.

---

## 🚀 Features
- Data preprocessing and feature engineering
- XGBoost model training
- Model evaluation
- Model saved using Pickle (.pkl)
- Flask REST API for deployment
- Real-time prediction using JSON input

---

## 🧠 Tech Stack
- Python
- Pandas, NumPy
- Scikit-learn
- XGBoost
- Flask
- Jupyter Notebook

---

## 📂 Project Structure
predictive-maintenance-ml-api/
├── app.py
├── predictive_maintenance.csv
├── predictive_maintenance_model.pkl
├── predictive_maintenance_xgboost.ipynb
├── requirements.txt


---

## ⚙️ How to Run

### 1. Install dependencies
pip install -r requirements.txt

### 2. Run Flask app
python app.py

### 3. Open in browser
http://127.0.0.1:5000/

---

## 📡 API Usage

### Endpoint
POST /predict

### Input
{
  "data": [300, 310, 1200, 40, 15, 0, 0, 1, 0, 0, 0, 1, 0]
}

### Output
{
  "prediction": 1
}

0 = No Failure  
1 = Failure

---

## 📊 Model Info
- Algorithm: XGBoost Classifier
- Binary classification (Failure / No Failure)
- Trained on industrial sensor data

---

## 👨‍💻 Author
End-to-end Machine Learning project for predictive maintenance use case.

---

## ⭐ Future Improvements
- Streamlit dashboard UI
- Cloud deployment (AWS / Render)
- Real-time IoT sensor integration
- Model optimization
