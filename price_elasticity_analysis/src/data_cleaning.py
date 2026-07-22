"""
Data Cleaning Module
====================
Handles data cleaning and validation for price elasticity analysis.

Removes invalid entries (negative prices/quantities, missing values, duplicates)
and prepares data for downstream analysis.
"""

import pandas as pd
import numpy as np
from typing import Tuple, Dict


def remove_negative_values(df: pd.DataFrame, columns: list = None) -> pd.DataFrame:
    """
    Remove rows with negative values in specified columns.
    
    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe
    columns : list, optional
        Columns to check for negative values. Defaults to ['Quantity', 'UnitPrice']
    
    Returns
    -------
    pd.DataFrame
        Dataframe with negative values removed
    """
    if columns is None:
        columns = ['Quantity', 'UnitPrice']
    
    initial_rows = len(df)
    
    for col in columns:
        if col in df.columns:
            df = df[df[col] > 0]
    
    removed_rows = initial_rows - len(df)
    print(f"Removed {removed_rows} rows with negative values")
    
    return df


def remove_missing_values(df: pd.DataFrame, subset: list = None) -> pd.DataFrame:
    """
    Remove rows with missing values in critical columns.
    
    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe
    subset : list, optional
        Columns to check for null values. Defaults to ['CustomerID', 'StockCode']
    
    Returns
    -------
    pd.DataFrame
        Dataframe with null values removed
    """
    if subset is None:
        subset = ['CustomerID', 'StockCode']
    
    initial_rows = len(df)
    df = df.dropna(subset=subset)
    removed_rows = initial_rows - len(df)
    
    print(f"Removed {removed_rows} rows with missing values in {subset}")
    
    return df


def remove_duplicates(df: pd.DataFrame, subset: list = None, keep: str = 'first') -> pd.DataFrame:
    """
    Remove duplicate rows.
    
    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe
    subset : list, optional
        Columns to consider for identifying duplicates
    keep : str
        Which duplicates to keep ('first', 'last', or False for all)
    
    Returns
    -------
    pd.DataFrame
        Dataframe with duplicates removed
    """
    initial_rows = len(df)
    df = df.drop_duplicates(subset=subset, keep=keep)
    removed_rows = initial_rows - len(df)
    
    print(f"Removed {removed_rows} duplicate rows")
    
    return df


def remove_outliers_iqr(df: pd.DataFrame, column: str, multiplier: float = 1.5) -> pd.DataFrame:
    """
    Remove outliers using IQR (Interquartile Range) method.
    
    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe
    column : str
        Column name to check for outliers
    multiplier : float
        IQR multiplier for outlier detection (typically 1.5)
    
    Returns
    -------
    pd.DataFrame
        Dataframe with outliers removed
    """
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    
    lower_bound = Q1 - multiplier * IQR
    upper_bound = Q3 + multiplier * IQR
    
    initial_rows = len(df)
    df = df[(df[column] >= lower_bound) & (df[column] <= upper_bound)]
    removed_rows = initial_rows - len(df)
    
    print(f"Removed {removed_rows} outliers from '{column}' (bounds: {lower_bound:.2f} - {upper_bound:.2f})")
    
    return df


def clean_data(df: pd.DataFrame, remove_price_outliers: bool = True,
               remove_quantity_outliers: bool = True) -> Tuple[pd.DataFrame, Dict]:
    """
    Apply comprehensive data cleaning pipeline.
    
    Parameters
    ----------
    df : pd.DataFrame
        Raw input dataframe
    remove_price_outliers : bool
        Whether to remove price outliers using IQR
    remove_quantity_outliers : bool
        Whether to remove quantity outliers using IQR
    
    Returns
    -------
    Tuple[pd.DataFrame, Dict]
        Cleaned dataframe and cleaning statistics
    """
    stats = {
        'initial_rows': len(df),
        'steps': []
    }
    
    # Step 1: Remove negative values
    initial = len(df)
    df = remove_negative_values(df)
    stats['steps'].append({'step': 'Remove negative values', 'rows_removed': initial - len(df)})
    
    # Step 2: Remove missing values
    initial = len(df)
    df = remove_missing_values(df)
    stats['steps'].append({'step': 'Remove missing values', 'rows_removed': initial - len(df)})
    
    # Step 3: Remove duplicates
    initial = len(df)
    df = remove_duplicates(df)
    stats['steps'].append({'step': 'Remove duplicates', 'rows_removed': initial - len(df)})
    
    # Step 4: Remove price outliers (optional)
    if remove_price_outliers:
        initial = len(df)
        df = remove_outliers_iqr(df, 'UnitPrice', multiplier=1.5)
        stats['steps'].append({'step': 'Remove price outliers', 'rows_removed': initial - len(df)})
    
    # Step 5: Remove quantity outliers (optional)
    if remove_quantity_outliers:
        initial = len(df)
        df = remove_outliers_iqr(df, 'Quantity', multiplier=1.5)
        stats['steps'].append({'step': 'Remove quantity outliers', 'rows_removed': initial - len(df)})
    
    stats['final_rows'] = len(df)
    stats['total_removed'] = stats['initial_rows'] - stats['final_rows']
    stats['retention_rate'] = (stats['final_rows'] / stats['initial_rows']) * 100
    
    return df, stats


def filter_by_product_volume(df: pd.DataFrame, min_transactions: int = 5) -> pd.DataFrame:
    """
    Keep only products with minimum transaction volume for elasticity calculation.
    
    Price elasticity requires variation in both price and quantity. Products
    with few transactions may give unreliable elasticity estimates.
    
    Parameters
    ----------
    df : pd.DataFrame
        Cleaned dataframe
    min_transactions : int
        Minimum number of transactions per product
    
    Returns
    -------
    pd.DataFrame
        Filtered dataframe
    """
    transaction_counts = df.groupby('StockCode').size()
    valid_products = transaction_counts[transaction_counts >= min_transactions].index
    
    initial_rows = len(df)
    df = df[df['StockCode'].isin(valid_products)]
    removed_rows = initial_rows - len(df)
    
    print(f"Kept {len(valid_products)} products with >= {min_transactions} transactions")
    print(f"Removed {removed_rows} rows from products with < {min_transactions} transactions")
    
    return df
