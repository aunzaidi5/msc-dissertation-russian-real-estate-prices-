"""
Model Training Pipeline
=======================

This script trains the Random Forest model:
1. Load cleaned dataset
2. Feature selection and preprocessing
3. Train/test split
4. Model hyperparameter tuning
5. Evaluate on test set
6. Save model and metrics
"""

import sys
sys.path.insert(0, '../src')

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import json

def main():
    print("=" * 60)
    print("STEP 2: MODEL TRAINING")
    print("=" * 60)
    
    # Load cleaned data
    print("\n[1/4] Loading cleaned dataset...")
    df = pd.read_csv('../data/real_estate_cleaned.csv')
    print(f"Loaded {len(df)} records")
    
    # Feature engineering (example)
    print("\n[2/4] Preparing features...")
    # Select numeric and encoded categorical features
    features = [col for col in df.columns if col not in ['price (Million)', 'date', 'time']]
    X = df[features].fillna(df[features].mean())
    y = df['price (Million)']
    
    print(f"Features: {features[:5]}... ({len(features)} total)")
    
    # Train/test split
    print("\n[3/4] Training Random Forest model...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    
    # Evaluate
    print("\n[4/4] Evaluating model...")
    y_pred = model.predict(X_test)
    
    mse = mean_squared_error(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print(f"\nModel Performance:")
    print(f"  R² Score: {r2:.4f}")
    print(f"  MAE: {mae:.4f} Million RUB")
    print(f"  RMSE: {np.sqrt(mse):.4f} Million RUB")
    
    # Feature importance
    importance = pd.DataFrame({
        'feature': features,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print(f"\nTop 5 Features:")
    print(importance.head())
    
    # Save metrics
    metrics = {
        'r2_score': float(r2),
        'mae': float(mae),
        'rmse': float(np.sqrt(mse))
    }
    with open('../data/model_metrics.json', 'w') as f:
        json.dump(metrics, f, indent=2)
    
    print(f"\n✓ Model metrics saved to: ../data/model_metrics.json")

if __name__ == '__main__':
    main()
