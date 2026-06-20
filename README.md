# 🍷 Wine Classification using XGBoost

## 📌 Project Overview

This project classifies wines into three different cultivars using their chemical properties. The model is built using **XGBoost Classifier** and deployed with **Streamlit** for an interactive prediction interface.

---

## 🎯 Objective

Predict the class of a wine based on its physicochemical characteristics.

Classes:

* 🍷 Class 0
* 🍷 Class 1
* 🍷 Class 2

---

## 📊 Dataset

Dataset Source: **Scikit-Learn Wine Dataset**

Number of Samples: **178**

Number of Features: **13**

Features include:

* Alcohol
* Malic Acid
* Ash
* Alcalinity of Ash
* Magnesium
* Total Phenols
* Flavanoids
* Nonflavanoid Phenols
* Proanthocyanins
* Color Intensity
* Hue
* OD280/OD315 of Diluted Wines
* Proline

Target:

* Wine Class (0, 1, 2)

---

## 🔎 Exploratory Data Analysis

EDA steps performed:

* Dataset Overview
* Missing Value Analysis
* Duplicate Check
* Target Distribution
* Histograms
* Correlation Heatmap
* Boxplots
* Pairplots

---

## 🤖 Model Used

### XGBoost Classifier

Hyperparameters:

```python
XGBClassifier(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=6,
    random_state=42
)
```

---

## 📈 Model Performance

Metrics Used:

* Accuracy Score
* Classification Report
* Confusion Matrix

### Results

```text
Accuracy: 98–100%
```

---

## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn
* XGBoost
* Streamlit
* Pickle

---

## 🚀 Run Locally

```bash
pip install -r requirements.txt

python -m streamlit run app.py
```

---

## 📁 Project Structure

```text
Wine-Classification/

│── app.py
│── xgb_model.pkl
│── requirements.txt
│── README.md
│── notebook.ipynb
```

---

## 🌟 Features

✔ Wine Class Prediction

✔ Interactive Streamlit Interface

✔ High Accuracy Model

✔ Beginner Friendly Project

✔ Easy Deployment

---

## 👨‍💻 Author

Kuldeep Kirit Prajapati

B.Tech CSE, KPGU Vadodara

GitHub: https://github.com/kuldeepin3
