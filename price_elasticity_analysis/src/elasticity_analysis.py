"""
Elasticity Analysis Module
===========================
Calculates price elasticity of demand and provides statistical analysis.

Price elasticity measures how responsive quantity demanded is to price changes.
A value > 1 indicates elastic demand (quantity sensitive to price),
< 1 indicates inelastic demand (quantity less sensitive to price).

Formula:
    Elasticity = (% Change in Quantity Demanded) / (% Change in Price)
"""

import pandas as pd
import numpy as np
from typing import Dict, Tuple, Optional


def calculate_elasticity(df: pd.DataFrame, agg_level: str = 'product',
                         price_agg: str = 'mean', qty_agg: str = 'sum') -> pd.DataFrame:
    """
    Calculate price elasticity of demand for products.
    
    Parameters
    ----------
    df : pd.DataFrame
        Cleaned transaction data with columns: StockCode, Quantity, UnitPrice
    agg_level : str
        Aggregation level ('product' groups by StockCode)
    price_agg : str
        How to aggregate prices ('mean', 'median', 'min', 'max')
    qty_agg : str
        How to aggregate quantities ('sum', 'mean', 'count')
    
    Returns
    -------
    pd.DataFrame
        Dataframe with elasticity calculated for each product
    """
    if agg_level == 'product':
        agg_dict = {
            'Quantity': qty_agg,
            'UnitPrice': price_agg
        }
        elasticity_df = df.groupby('StockCode').agg(agg_dict).reset_index()
    else:
        raise ValueError(f"Unknown aggregation level: {agg_level}")
    
    elasticity_df = elasticity_df.rename(columns={
        'Quantity': 'Quantity_Agg',
        'UnitPrice': 'UnitPrice_Agg'
    })
    
    # Calculate percentage changes
    elasticity_df['Quantity_PctChange'] = elasticity_df['Quantity_Agg'].pct_change()
    elasticity_df['Price_PctChange'] = elasticity_df['UnitPrice_Agg'].pct_change()
    
    # Handle infinite values
    elasticity_df = elasticity_df.replace([np.inf, -np.inf], np.nan)
    
    # Calculate elasticity
    elasticity_df['Elasticity'] = (
        elasticity_df['Quantity_PctChange'] / elasticity_df['Price_PctChange']
    )
    
    # Remove rows with NaN elasticity (occurs at first row due to pct_change, 
    # or when price change is 0)
    elasticity_df = elasticity_df.dropna(subset=['Elasticity'])
    elasticity_df = elasticity_df[elasticity_df['Elasticity'].apply(
        lambda x: np.isfinite(x)
    )]
    
    return elasticity_df


def calculate_elasticity_by_time_period(df: pd.DataFrame, period: str = 'Month') -> pd.DataFrame:
    """
    Calculate elasticity for each time period (Month, Year, etc.).
    
    Useful for understanding how elasticity varies over time.
    
    Parameters
    ----------
    df : pd.DataFrame
        Data with InvoiceDate parsed (must have Month/Year/etc columns)
    period : str
        Time period column name ('Month', 'Year', 'Date')
    
    Returns
    -------
    pd.DataFrame
        Elasticity by product and time period
    """
    if period not in df.columns:
        raise ValueError(f"Column '{period}' not found. Ensure InvoiceDate is parsed first.")
    
    results = []
    
    for period_val in df[period].unique():
        period_data = df[df[period] == period_val]
        elasticity_df = calculate_elasticity(period_data)
        elasticity_df[period] = period_val
        results.append(elasticity_df)
    
    if results:
        return pd.concat(results, ignore_index=True)
    else:
        return pd.DataFrame()


def classify_elasticity(elasticity_value: float) -> str:
    """
    Classify elasticity into business categories.
    
    Parameters
    ----------
    elasticity_value : float
        Elasticity coefficient
    
    Returns
    -------
    str
        Classification: 'Highly Elastic', 'Elastic', 'Unit Elastic', 'Inelastic', 'Highly Inelastic'
    """
    abs_elasticity = abs(elasticity_value)
    
    if abs_elasticity > 1.5:
        return 'Highly Elastic'
    elif abs_elasticity > 1.0:
        return 'Elastic'
    elif 0.9 <= abs_elasticity <= 1.1:
        return 'Unit Elastic'
    elif abs_elasticity > 0:
        return 'Inelastic'
    else:
        return 'Highly Inelastic'


def get_elasticity_statistics(elasticity_df: pd.DataFrame) -> Dict:
    """
    Compute comprehensive statistics on calculated elasticities.
    
    Parameters
    ----------
    elasticity_df : pd.DataFrame
        Dataframe with 'Elasticity' column
    
    Returns
    -------
    Dict
        Statistics including mean, median, quartiles, classifications
    """
    elasticity_col = elasticity_df['Elasticity']
    
    # Classification distribution
    classifications = elasticity_col.apply(classify_elasticity).value_counts().to_dict()
    
    stats = {
        'count': len(elasticity_col),
        'mean': elasticity_col.mean(),
        'median': elasticity_col.median(),
        'std': elasticity_col.std(),
        'min': elasticity_col.min(),
        'max': elasticity_col.max(),
        'q25': elasticity_col.quantile(0.25),
        'q75': elasticity_col.quantile(0.75),
        'iqr': elasticity_col.quantile(0.75) - elasticity_col.quantile(0.25),
        'classifications': classifications,
        'elastic_percentage': (
            (classifications.get('Highly Elastic', 0) + 
             classifications.get('Elastic', 0)) / len(elasticity_col) * 100
        ),
        'inelastic_percentage': (
            (classifications.get('Inelastic', 0) + 
             classifications.get('Highly Inelastic', 0)) / len(elasticity_col) * 100
        )
    }
    
    return stats


def get_elasticity_by_price_bracket(df: pd.DataFrame, elasticity_df: pd.DataFrame,
                                    n_brackets: int = 5) -> pd.DataFrame:
    """
    Calculate average elasticity for products in different price brackets.
    
    Useful for understanding how elasticity varies with price level.
    
    Parameters
    ----------
    df : pd.DataFrame
        Original transaction data
    elasticity_df : pd.DataFrame
        Elasticity calculation results
    n_brackets : int
        Number of price brackets
    
    Returns
    -------
    pd.DataFrame
        Average elasticity by price bracket
    """
    bracket_elasticity = elasticity_df.copy()
    bracket_elasticity['Price_Bracket'] = pd.qcut(
        bracket_elasticity['UnitPrice_Agg'],
        q=n_brackets,
        labels=[f'Bracket_{i+1}' for i in range(n_brackets)],
        duplicates='drop'
    )
    
    bracket_stats = bracket_elasticity.groupby('Price_Bracket').agg({
        'Elasticity': ['mean', 'median', 'std', 'count'],
        'UnitPrice_Agg': ['min', 'max', 'mean']
    }).round(4)
    
    return bracket_stats


def get_elasticity_insights(elasticity_df: pd.DataFrame) -> Dict:
    """
    Generate business insights from elasticity analysis.
    
    Parameters
    ----------
    elasticity_df : pd.DataFrame
        Elasticity calculation results
    
    Returns
    -------
    Dict
        Key business insights and recommendations
    """
    stats = get_elasticity_statistics(elasticity_df)
    
    # Identify products with extreme elasticity
    elastic_products = elasticity_df[
        elasticity_df['Elasticity'].apply(lambda x: abs(x) > 1.5)
    ].nlargest(5, 'Elasticity')[['StockCode', 'Elasticity', 'UnitPrice_Agg', 'Quantity_Agg']]
    
    inelastic_products = elasticity_df[
        elasticity_df['Elasticity'].apply(lambda x: abs(x) < 0.5)
    ].nsmallest(5, 'Elasticity')[['StockCode', 'Elasticity', 'UnitPrice_Agg', 'Quantity_Agg']]
    
    insights = {
        'overall_elasticity': stats['mean'],
        'elasticity_type': 'Elastic' if stats['mean'] > 1 else 'Inelastic',
        'elastic_product_percentage': stats['elastic_percentage'],
        'inelastic_product_percentage': stats['inelastic_percentage'],
        'most_elastic_products': elastic_products.to_dict('records'),
        'most_inelastic_products': inelastic_products.to_dict('records'),
        'business_implications': _generate_implications(stats)
    }
    
    return insights


def _generate_implications(stats: Dict) -> Dict:
    """
    Generate business implications based on elasticity statistics.
    """
    mean_elasticity = stats['mean']
    elastic_pct = stats['elastic_percentage']
    
    implications = {}
    
    if mean_elasticity > 1:
        implications['pricing_strategy'] = (
            'Average demand is elastic. Price increases will reduce total revenue. '
            'Consider volume-based strategies.'
        )
    else:
        implications['pricing_strategy'] = (
            'Average demand is inelastic. Price increases can boost revenue without '
            'significant volume loss.'
        )
    
    if elastic_pct > 50:
        implications['portfolio_observation'] = (
            'Over half of products show elastic demand. Requires careful pricing strategy '
            'to maintain revenues.'
        )
    else:
        implications['portfolio_observation'] = (
            'Most products show inelastic demand, providing pricing flexibility. '
            'Good margin protection opportunity.'
        )
    
    return implications
