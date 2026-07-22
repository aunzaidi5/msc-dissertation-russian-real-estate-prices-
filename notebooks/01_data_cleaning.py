"""
Data Cleaning Pipeline for Russian Real Estate Dataset
======================================================

This script performs comprehensive data cleaning:
1. Load raw CSV
2. Validate prices (remove negatives/zeros)
3. Encode categorical variables
4. Convert date/time columns
5. Normalize price values
6. Remove outliers using IQR method
7. Save cleaned dataset

Output: data/real_estate_cleaned.csv
"""

import sys
sys.path.insert(0, '../src')

from data_utils import (
    load_data, validate_prices, encode_categorical, 
    convert_datetime, normalize_price, remove_outliers, get_summary_stats
)

def main():
    print("=" * 60)
    print("STEP 1: DATA CLEANING")
    print("=" * 60)
    
    # Load raw data
    print("\n[1/6] Loading dataset...")
    df = load_data('../data/real_estate_data.csv')
    print(f"Loaded {len(df)} records")
    
    # Validate prices
    print("\n[2/6] Validating prices...")
    df = validate_prices(df)
    
    # Encode categorical variables
    print("\n[3/6] Encoding categorical variables...")
    df = encode_categorical(df)
    
    # Convert datetime
    print("\n[4/6] Converting date/time columns...")
    df = convert_datetime(df)
    
    # Normalize prices
    print("\n[5/6] Normalizing prices...")
    df = normalize_price(df, scale_factor=1_000_000)
    
    # Remove outliers
    print("\n[6/6] Removing outliers...")
    df = remove_outliers(df, price_col='price (Million)', method='iqr')
    
    # Summary
    get_summary_stats(df)
    
    # Save cleaned data
    output_path = '../data/real_estate_cleaned.csv'
    df.to_csv(output_path, index=False)
    print(f"\n✓ Cleaned dataset saved to: {output_path}")
    
    return df

if __name__ == '__main__':
    df_clean = main()
