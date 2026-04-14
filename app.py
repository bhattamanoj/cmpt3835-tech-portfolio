# Random Forest Revenue Modeling and Evaluation

## Project Summary
This project focuses on the modeling stage. We framed the task as a regression problem and used a tuned Random Forest model to predict daily solar revenue.

## Problem
We needed a model that could capture non-linear behavior between production, market price, and recent revenue history.

## What We Did
- structured the task as daily revenue regression
- used time-aware splitting to reduce leakage
- reviewed MAE, RMSE, and MAPE
- compared actual and predicted values
- interpreted where the model worked well and where it still missed spikes

## Tools Used
Python, scikit-learn, pandas, matplotlib

## Code
- `code/modeling_lab4.ipynb` – modeling notebook export
- `code/evaluate_model_outputs.py` – script to reproduce basic performance outputs

## Main Evidence
- model metrics chart
- actual versus predicted chart
- top 10 feature importance chart
