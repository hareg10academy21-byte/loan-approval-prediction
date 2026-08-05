# Loan Approval Prediction

## Project Overview

This project aims to build a Machine Learning model that predicts whether a loan application will be approved based on customer information such as income, education, credit history, loan amount, and other financial details.

The project is being developed step by step using professional Machine Learning engineering practices, including data analysis, preprocessing, model training, testing, documentation, and Git version control.

---

## Business Problem

Banks receive many loan applications every day. Reviewing every application manually takes time and requires careful evaluation.

The goal of this project is to develop a Machine Learning model that can assist bank employees by predicting whether a loan application is likely to be approved based on historical loan data. The model is designed to support decision-making, not replace human judgment.

---

## Dataset

**Dataset Name:** `dataset-selected-columns.csv`

The dataset contains historical loan application records.

Some of the available features include:

* Gender
* Married
* Dependents
* Education
* Self_Employed
* ApplicantIncome
* CoapplicantIncome
* LoanAmount
* Loan_Amount_Term
* Credit_History
* Property_Area

**Target Variable**

* Loan_Status (Approved or Not Approved)

The dataset is stored in:

```text
data/raw/dataset-selected-columns.csv
```

---

## Project Structure

```text
loan-approval-prediction/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_eda.ipynb
│   └── 03_model_experiments.ipynb
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── train.py
│   ├── predict.py
│   ├── evaluate.py
│   └── utils.py
│
├── tests/
│
├── reports/
│
├── requirements.txt
├── README.md
├── .gitignore
└── main.py
```

### Folder Description

| Folder/File          | Purpose                                                            |
| -------------------- | ------------------------------------------------------------------ |
| `data/`              | Stores the original and processed datasets.                        |
| `notebooks/`         | Used for experimentation, exploration, and visualization.          |
| `src/`               | Contains the reusable source code for the project.                 |
| `tests/`             | Contains unit tests to verify the code works correctly.            |
| `reports/`           | Stores figures and the final project report.                       |
| `.github/workflows/` | Contains GitHub Actions workflows for Continuous Integration (CI). |
| `README.md`          | Explains the project and how to use it.                            |
| `requirements.txt`   | Lists all Python packages required to run the project.             |
| `main.py`            | Main entry point for running the application.                      |

---

## Current Progress

### ✅ Completed

* Project repository created
* Professional folder structure created
* Dataset added
* Initial documentation started

### 🔄 In Progress

* Data understanding

### ⏳ Upcoming Tasks

* Exploratory Data Analysis (EDA)
* Data preprocessing
* Feature engineering
* Logistic Regression model
* Model evaluation
* Prediction pipeline
* Testing
* Final report

---

## Technologies

The project will use:

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* Jupyter Notebook
* Git
* GitHub
* GitHub Actions

---

## Learning Goal

This project is part of a professional AI Engineering learning journey.

The objective is not only to build a Machine Learning model but also to learn how professional AI Engineers organize projects, write clean code, test their work, document their solutions, and use Git and GitHub effectively.

---

## Author

**Haregeweyn Ataklt**

Software Engineering Student

Aspiring AI Engineer
