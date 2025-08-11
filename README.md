# Ionosphere Signal Prediction (KNN + Flask)

This project is a **web-based machine learning application** that predicts the quality of radar signals received from the ionosphere using a **K-Nearest Neighbors (KNN) classifier**. The model is trained on the **Ionosphere dataset** from the UCI Machine Learning Repository.

The goal is to classify radar signal returns as **Good Signal** (likely indicating a structure in the ionosphere) or **Bad Signal** (no significant structure).

---

## 🔹 Features
- **K-Nearest Neighbors classifier** trained on the Ionosphere dataset
- Minimal web form: only 6 numeric feature inputs required
- Example placeholder values to guide users
- Prediction output includes **classification** and **confidence percentage**
- Simple, responsive Flask interface

---

## 📂 Project Structure

```ionosphere-knn/
│
├── app.py # Flask application for predictions
├── model.py # KNN model training script
├── ionosphere_knn_model.pkl # Trained KNN model file
├── templates/
│ └── index.html # Frontend form template
├── requirements.txt # Project dependencies
└── README.md # Project documentation
```
---

## 📊 Dataset

The [Ionosphere dataset](https://archive.ics.uci.edu/ml/datasets/ionosphere) contains 351 radar signal observations with 34 numeric features each.  

The target variable:
- **g** → Good signal (converted to 1)
- **b** → Bad signal (converted to 0)

---

## 🖥 Prediction Logic

- User provides **6 selected features**.
- Remaining feature values are set to 0.
- The model returns:
  - **Good Signal** → Likely presence of ionospheric structure  
  - **Bad Signal** → No significant structure  
- A **confidence score (%)** is also displayed.

---

## 📦 Requirements

- Flask  
- scikit-learn  
- pandas  
- numpy  
- joblib  

Install dependencies with:

```bash
pip install -r requirements.txt
---
📷 Screenshot
