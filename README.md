# Loan Approval Prediction

## Project Overview

This project aims to build a Machine Learning model that predicts whether a loan application will be approved based on customer information such as income, education, credit history, loan amount, and other financial details.

The project is being developed using professional Machine Learning engineering practices, including:

- Data understanding
- Exploratory Data Analysis (EDA)
- Data preprocessing
- Feature engineering
- Train/test splitting
- Model experimentation
- Model evaluation
- Reusable Python source code
- Unit testing
- Git and GitHub version control
- Continuous Integration (CI)

---

## Business Problem

Banks receive many loan applications every day. Reviewing every application manually takes time and requires careful evaluation.

The goal of this project is to develop a Machine Learning model that can assist bank employees by predicting whether a loan application is likely to be approved based on historical loan data.

The model is designed to **support decision-making, not replace human judgment**.

---

## Dataset

**Dataset Name:** `dataset-selected-columns.csv`

The dataset contains historical loan application records.

The dataset contains the following 13 original columns:

- `Loan_ID`
- `Gender`
- `Married`
- `Dependents`
- `Education`
- `Self_Employed`
- `ApplicantIncome`
- `CoapplicantIncome`
- `LoanAmount`
- `Loan_Amount_Term`
- `Credit_History`
- `Property_Area`
- `Loan_Status`

### Target Variable

- `Loan_Status`

Where:

- `1` = Loan Approved
- `0` = Loan Not Approved

The raw dataset is stored in:

```text
data/raw/dataset-selected-columns.csv
Data Preprocessing and Feature Engineering

The dataset contains both numerical and categorical features.

Categorical variables are converted into numerical representations so that Machine Learning algorithms can process them.

Encoding performed
Gender
Male → 1
Female → 0
Married
Yes → 1
No → 0
Education
Graduate → 1
Not Graduate → 0
Self_Employed
Yes → 1
No → 0
Dependents
0, 1, 2 remain numeric
3+ → 3
Property Area

Property_Area is categorical with three categories:

Rural
Semiurban
Urban

It is converted using one-hot encoding.

The resulting columns are:

Property_Area_Semiurban
Property_Area_Urban

Rural is represented by the reference category.

Loan ID

Loan_ID is an identifier and does not contain useful predictive information.

Therefore, it is removed before model training to prevent the model from learning from an arbitrary identifier.

Train/Test Split

The dataset is divided into training and testing sets using an 80/20 split.

Stratified splitting is used to preserve the distribution of the target variable in both datasets.

Training set: approximately 80%
Testing set: approximately 20%
Target Distribution

The resulting target distributions are:

Training set

Loan_Status
1    0.710526
0    0.289474

Testing set

Loan_Status
1    0.714286
0    0.285714

The distributions are very similar between the training and testing sets. This indicates that stratification successfully preserved the target-class proportions.

Project Structure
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
│   ├── 03_feature_engineering.ipynb
│   └── 04_model_experiments.ipynb
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── data_split.py
│   ├── train.py
│   ├── predict.py
│   └── evaluate.py
│
├── tests/
│
├── reports/
│
├── requirements.txt
├── README.md
├── .gitignore
└── main.py
Folder Description
Folder/File	Purpose
data/	Stores raw and processed datasets.
notebooks/	Used for experimentation, exploration, visualization, and analysis.
src/	Contains reusable production-oriented Python code.
tests/	Contains unit tests for verifying the source code.
reports/	Stores project reports and generated figures.
.github/workflows/	Contains GitHub Actions CI workflows.
README.md	Provides project documentation.
requirements.txt	Lists required Python packages.
main.py	Main application entry point.
Current Progress
✅ Completed
Project repository created
Professional project structure created
Dataset added
Data columns verified
Data understanding completed
Exploratory Data Analysis completed
Categorical feature encoding implemented
Property_Area converted using one-hot encoding
Loan_ID identified as an identifier and removed from model features
Target variable separated from input features
Train/test split implemented
Stratified train/test splitting implemented
Training and testing target distributions verified
Reusable data splitting function created in src/data_split.py
🔄 Current Stage
Model experimentation
⏳ Upcoming Tasks
Establish baseline model
Train Logistic Regression
Train additional classification models
Compare model performance
Evaluate models using appropriate classification metrics
Hyperparameter tuning
Select the best model
Build prediction pipeline
Add unit tests
Improve CI pipeline
Complete final report
Technologies

The project uses:

Python
Pandas
NumPy
Matplotlib
Scikit-learn
Jupyter Notebook
Git
GitHub
GitHub Actions
Learning Goal

This project is part of a professional AI Engineering learning journey.

The objective is not only to build a Machine Learning model, but also to understand how professional AI Engineers:

Organize Machine Learning projects
Perform data analysis
Build reusable preprocessing pipelines
Engineer useful features
Train and evaluate models
Write clean and maintainable Python code
Test Machine Learning components
Use Git and GitHub effectively
Automate quality checks using CI
Author

Haregeweyn Ataklt

Software Engineering Student

Aspiring AI Engineer