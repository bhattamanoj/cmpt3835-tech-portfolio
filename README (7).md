# SPICE Solar Revenue Intelligence Dashboard

## Project Summary
We built this project to turn raw SPICE solar data and Alberta electricity market data into one usable decision-support dashboard. The final app lets users explore the data, predict daily revenue, review model performance, and understand what drives the prediction.

## Problem
SPICE already had solar production data, but the raw files were difficult to use for revenue analysis and day-to-day interpretation. We wanted one connected workflow that could move from data to model to deployment.

## What We Did
- cleaned and merged solar and market data
- created time-aware features for modeling
- trained and tuned a Random Forest model
- deployed the final workflow in Streamlit
- added XAI pages and a small chatbot feature

## Tools Used
Python, pandas, scikit-learn, Streamlit, joblib, matplotlib, SHAP-style explanation, sentence-transformers, transformers

## Files in This Folder
- `code/app.py` – main Streamlit app
- `code/requirements.txt` – dependencies
- `code/best_rf_model.joblib` – saved model
- CSV files for metrics, feature importance, and evaluation outputs
- screenshots in `assets/`

## Results
The dashboard gives users one place to review production patterns, evaluate revenue behavior, generate predictions, and inspect model drivers.

## Live App
https://myappapp-yoenasnkm57a5a4nj9gqlx.streamlit.app/
