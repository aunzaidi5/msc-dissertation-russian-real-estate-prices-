"""
Data Loading Module
====================
Handles loading and initial validation of retail data for price elasticity analysis.

The dataset should contain transaction-level data with product information,
pricing, and quantity sold.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Tuple, Optional


def load_data(filepath: str) -> pd.DataFrame:
    """
    Load retail data from Excel or CSV file.
    
    Parameters
    ----------
    filepath : str
        Path to the data file (Excel or CSV)
    
    Returns
    -------
    pd.DataFrame
        Loaded dataframe
    
    Raises
    ------
    FileNotFoundError
        If file does not exist
    ValueError
        If file format is unsupported
    """
    filepath = Path(filepath)
    
    if not filepath.exists():
        raise FileNotFoundError(f"Data file not found: {filepath}")
    
    if filepath.suffix.lower() == '.xlsx':
        df = pd.read_excel(filepath)
    elif filepath.suffix.lower() == '.csv':
        df = pd.read_csv(filepath)
    else:
        raise ValueError(f"Unsupported file format: {filepath.suffix}")
    
    return df


def validate_schema(df: pd.DataFrame, required_columns: Optional[list] = None) -> bool:
    """
    Validate that the dataframe has required columns for elasticity analysis.
    
    Parameters
    ----------
    df : pd.DataFrame
        Dataframe to validate
    required_columns : list, optional
        List of required columns. If None, uses defaults:
        ['InvoiceNo', 'StockCode', 'Quantity', 'UnitPrice', 'CustomerID', 'InvoiceDate']
    
    Returns
    -------
    bool
        True if valid, raises ValueError otherwise
    
    Raises
    ------
    ValueError
        If required columns are missing
    """
    if required_columns is None:
        required_columns = ['InvoiceNo', 'StockCode', 'Quantity', 'UnitPrice', 
                           'CustomerID', 'InvoiceDate']
    
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")
    
    return True


def get_data_summary(df: pd.DataFrame) -> dict:
    """
    Get basic statistics about the loaded dataset.
    
    Parameters
    ----------
    df : pd.DataFrame
        Dataframe to summarize
    
    Returns
    -------
    dict
        Summary statistics including shape, data types, null values, price range
    """
    null_percentage = (df.isnull().sum() / len(df)) * 100
    
    summary = {
        'total_rows': df.shape[0],
        'total_columns': df.shape[1],
        'columns': list(df.columns),
        'data_types': df.dtypes.to_dict(),
        'null_percentage': null_percentage.to_dict(),
        'price_range': {
            'min': df['UnitPrice'].min(),
            'max': df['UnitPrice'].max(),
            'mean': df['UnitPrice'].mean()
        },
        'quantity_range': {
            'min': df['Quantity'].min(),
            'max': df['Quantity'].max(),
            'mean': df['Quantity'].mean()
        }
    }
    
    return summary


def parse_invoice_date(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert InvoiceDate to datetime and extract date/time components.
    
    Parameters
    ----------
    df : pd.DataFrame
        Dataframe with InvoiceDate column
    
    Returns
    -------
    pd.DataFrame
        Dataframe with parsed datetime columns
    """
    df = df.copy()
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['Date'] = df['InvoiceDate'].dt.date
    df['Time'] = df['InvoiceDate'].dt.time
    df['Month'] = df['InvoiceDate'].dt.month
    df['Year'] = df['InvoiceDate'].dt.year
    
    return df
