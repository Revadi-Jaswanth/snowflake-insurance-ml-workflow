
# End-to-End Insurance Cost Prediction ML Workflow Using Snowflake

## Overview

This project implements an end-to-end machine learning workflow in Snowflake for predicting medical insurance charges.

The project uses an XGBoost regression model and demonstrates data preparation, model training, evaluation, model registration, warehouse inference, automated prediction using Snowflake Streams and Tasks, and a Streamlit application for interactive predictions.

## Live Application

[Launch Insurance Cost Predictor](https://app.snowflake.com/fjwdtrd/xl97770/#/streamlit-apps/INSURANCE_ML.ML_PIPE.INSURANCE_COST_PREDICTOR)

Note: The application requires authorized Snowflake access and an active Snowflake account.

Public URL: [Insurance Cost Predictor](https://jaswanth-insurance-predictor.streamlit.app/)

## Machine Learning Problem

Regression

The objective is to predict insurance charges based on customer information.

## Dataset

[Medical Cost Personal Dataset - Kaggle](https://www.kaggle.com/datasets/mirichoi0218/insurance)

### Features

- Age
- Sex
- BMI
- Children
- Smoker
- Region

### Target

- Charges

### Dataset Distribution

| Dataset | Records |
|---------|---------|
| Total | 1338 |
| Training (80%) | 1070 |
| Testing (20%) | 268 |

## Machine Learning Model

XGBoost Regressor

### Evaluation Results

| Metric | Value |
|--------|-------|
| MAE | 2762.88 |
| RMSE | 4765.35 |
| R² Score | 0.8281 |

## Snowflake Architecture

```text
Insurance Dataset
        |
        v
Data Preparation
        |
        v
Train/Test Split
        |
        v
XGBoost Regression
        |
        v
Model Evaluation
        |
        v
Snowflake Model Registry
        |
        v
INSURANCE_CHARGES_MODEL V2
        |
        +----------------------+
        |                      |
        v                      v
Incoming Data             Streamlit App
        |                      |
        v                      v
Snowflake Stream       Model V2 Inference
        |
        v
Triggered Task
        |
        v
Stored Procedure
        |
        v
Model Inference
        |
        v
INSURANCE_PREDICTIONS
```

## Technologies Used

- Snowflake
- Snowpark Python
- Snowflake ML
- XGBoost
- Scikit-learn
- Pandas
- NumPy
- SQL
- Streamlit
- Git and GitHub

## Snowflake Resources

| Resource | Name |
|----------|------|
| Warehouse | ML_PIPELINE_WH |
| Database | INSURANCE_ML |
| Schema | ML_PIPE |
| Model | INSURANCE_CHARGES_MODEL |
| Model Version | V2 |
| Stream | INSURANCE_INCOMING_STREAM |
| Procedure | PROCESS_INSURANCE_PREDICTIONS |
| Task | INSURANCE_PREDICTION_TASK |
| Application | INSURANCE_COST_PREDICTOR |

## Project Structure

```text
snowflake-insurance-ml-workflow/
├── 01_setup.sql
├── 02_rebuild_environment.sql
├── insurance_ml_training.ipynb
├── streamlit_app.py/
│   ├── .streamlit/
│   ├── streamlit_app.py
│   ├── snowflake.yml
│   └── pyproject.toml
└── README.md
```

## Key Features

- End-to-end machine learning workflow
- XGBoost regression model
- Snowflake Model Registry and versioning
- SQL-based warehouse inference
- Event-driven automated predictions
- Interactive Streamlit application
- GitHub version control
- Reproducible environment setup

## Project Restoration

The project was successfully restored in a new Snowflake account using the existing GitHub repository.

The database resources, dataset, trained model, automated prediction pipeline and Streamlit application were recreated and tested.

## Deployment Status

- Data Preparation: Completed
- Model Training: Completed
- Model Registration: Completed
- Warehouse Inference: Verified
- Automated Prediction Pipeline: Verified
- Streamlit Application: Deployed

## Author

Revadi Jaswanth

[GitHub Profile](https://github.com/Revadi-Jaswanth)
