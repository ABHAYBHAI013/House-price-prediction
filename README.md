# 🏠 Smart House Price Predictor

A Machine Learning web application that predicts the estimated selling price of a house based on its features. This project is built using **Python, Scikit-learn, and Streamlit** and is deployed for real-time predictions.

---



## 📌 Features

- 🏠 Predict house prices instantly
- 📊 User-friendly Streamlit interface
- 🤖 Machine Learning powered prediction
- ⚡ Real-time prediction
- 📱 Responsive and clean UI

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib

---

## 📂 Dataset

- **Total Records:** 545
- **Input Features:** 14
- **Target Variable:** Price

### Features Used

- Area
- Bedrooms
- Bathrooms
- Stories
- Parking
- Area per Room (Feature Engineered)
- Main Road
- Guest Room
- Basement
- Hot Water Heating
- Air Conditioning
- Preferred Area
- Furnishing Status

---

## 🧠 Machine Learning Workflow

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Outlier Detection & Treatment (IQR Method)
- Feature Engineering
- One-Hot Encoding
- Feature Scaling
- Model Training
- Cross Validation
- Hyperparameter Tuning
- Model Evaluation
- Streamlit Deployment

---

## 📈 Model Performance

| Model | R² Score |
|--------|---------:|
| **Linear Regression** ✅ | **0.655** |
| Stacking Regressor | 0.638 |
| Random Forest | 0.623 |
| Decision Tree | 0.242 |
| XGBoost | 0.203 |

### Final Model

✅ **Linear Regression**

- Test R² Score: **65.5%**
- Cross Validation Score: **62.3%**

---

## 📁 Project Structure

```
House-Price-Prediction/
│
├── app.py
├── LinearRegression_model.pkl
├── scaler.pkl
├── columns.pkl
├── requirements.txt
├── README.md
└── house_price.ipynb
```

---

## ▶️ Run Locally

```bash
git clone https://github.com/ABHAYBHAI013/House-Price-Prediction.git

cd House-Price-Prediction

pip install -r requirements.txt

streamlit run app.py
```

---

## 📷 Application Preview

> Add screenshots of your Streamlit application here after deployment.

---

## 👨‍💻 Developer

**Abhay Solanki**

- GitHub: https://github.com/ABHAYBHAI013

---

## ⭐ If you like this project

Please consider giving this repository a **Star ⭐**.