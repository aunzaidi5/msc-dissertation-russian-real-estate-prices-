"""
Data utilities for real estate price prediction project.
Handles data loading, cleaning, encoding, and preprocessing.
"""

import pandas as pd
import numpy as np


def load_data(filepath):
    """Load CSV dataset."""
    return pd.read_csv(filepath)


def validate_prices(df):
    """Remove records with invalid prices (<=0)."""
    initial_count = len(df)
    df_clean = df[df['price'] > 0].copy()
    removed = initial_count - len(df_clean)
    print(f"Removed {removed} records with invalid prices (price <= 0)")
    return df_clean


def encode_categorical(df):
    """Encode categorical variables as per dataset documentation."""
    df_encoded = df.copy()
    
    # Building type: 0=Other, 1=Panel, 2=Monolithic, 3=Brick, 4=Blocky, 5=Wooden
    if 'building_type' in df_encoded.columns:
        building_map = {0: 'Other', 1: 'Panel', 2: 'Monolithic', 3: 'Brick', 4: 'Blocky', 5: 'Wooden'}
        df_encoded['building_type'] = df_encoded['building_type'].replace(building_map)
    
    # Object type: 1=Secondary Real Estate, 11=New Building
    if 'object_type' in df_encoded.columns:
        object_map = {1: 'Secondary Real Estate', 11: 'New Building'}
        df_encoded['object_type'] = df_encoded['object_type'].replace(object_map)
    
    return df_encoded


def convert_datetime(df):
    """Convert date and time columns to datetime type."""
    df_dt = df.copy()
    if 'date' in df_dt.columns:
        df_dt['date'] = pd.to_datetime(df_dt['date'])
    if 'time' in df_dt.columns:
        df_dt['time'] = pd.to_datetime(df_dt['time'])
    return df_dt


def normalize_price(df, scale_factor=1_000_000):
    """Normalize price by dividing by scale factor (default: 1 million)."""
    df_norm = df.copy()
    if 'price' in df_norm.columns:
        df_norm['price'] = df_norm['price'] / scale_factor
        df_norm = df_norm.rename(columns={'price': 'price (Million)'})
    return df_norm


def remove_outliers(df, price_col='price (Million)', method='iqr'):
    """Remove price outliers using IQR method."""
    if method == 'iqr':
        Q1 = df[price_col].quantile(0.25)
        Q3 = df[price_col].quantile(0.75)
        IQR = Q3 - Q1
        
        # Define outlier threshold (1.5 * IQR above Q3)
        threshold = Q3 + (1.5 * IQR)
        
        df_clean = df[df[price_col] < threshold].copy()
        removed = len(df) - len(df_clean)
        print(f"Removed {removed} outlier records (price > {threshold:.2f} Million)")
        
        return df_clean
    else:
        return df


def get_summary_stats(df):
    """Print summary statistics."""
    print("\n=== Dataset Summary ===")
    print(f"Shape: {df.shape}")
    print(f"\nMissing values:\n{df.isnull().sum()}")
    print(f"\nData types:\n{df.dtypes}")
    print(f"\nBasic statistics:\n{df.describe()}")
