"""
Price Elasticity Analysis Pipeline
===================================

Main orchestrator script that runs the complete price elasticity analysis pipeline:
1. Load retail data
2. Clean and validate
3. Calculate price elasticity
4. Generate statistics and insights
5. Create visualizations
6. Export results to CSV
"""

import pandas as pd
import sys
from pathlib import Path
import json

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from data_loading import load_data, validate_schema, get_data_summary, parse_invoice_date
from data_cleaning import clean_data, filter_by_product_volume
from elasticity_analysis import (
    calculate_elasticity, get_elasticity_statistics, 
    get_elasticity_by_price_bracket, get_elasticity_insights,
    calculate_elasticity_by_time_period
)
from visualization import (
    plot_elasticity_distribution, plot_price_vs_quantity,
    plot_elasticity_classification, plot_correlation_heatmap
)


def run_pipeline(data_path: str, output_dir: str = 'results',
                 remove_outliers: bool = True) -> dict:
    """
    Execute complete price elasticity analysis pipeline.
    
    Parameters
    ----------
    data_path : str
        Path to input data file (Excel or CSV)
    output_dir : str
        Directory to save results and visualizations
    remove_outliers : bool
        Whether to remove statistical outliers during cleaning
    
    Returns
    -------
    dict
        Pipeline results including statistics, insights, and file paths
    """
    
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    print("\n" + "="*70)
    print("PRICE ELASTICITY ANALYSIS PIPELINE")
    print("="*70 + "\n")
    
    # Step 1: Load Data
    print("STEP 1: Loading data...")
    print("-" * 70)
    df = load_data(data_path)
    validate_schema(df)
    
    initial_summary = get_data_summary(df)
    print(f"Loaded {initial_summary['total_rows']:,} transactions with {initial_summary['total_columns']} columns")
    print(f"Price range: £{initial_summary['price_range']['min']:.2f} - £{initial_summary['price_range']['max']:.2f}")
    print(f"Quantity range: {initial_summary['quantity_range']['min']} - {initial_summary['quantity_range']['max']} units")
    
    # Step 2: Parse dates
    print("\nSTEP 2: Parsing date/time information...")
    print("-" * 70)
    df = parse_invoice_date(df)
    print("Date parsing complete. Extracted: Date, Time, Month, Year")
    
    # Step 3: Clean Data
    print("\nSTEP 3: Cleaning data...")
    print("-" * 70)
    df_cleaned, cleaning_stats = clean_data(df, remove_price_outliers=remove_outliers,
                                            remove_quantity_outliers=remove_outliers)
    
    print(f"\nData cleaning summary:")
    for step in cleaning_stats['steps']:
        print(f"  • {step['step']}: {step['rows_removed']:,} rows removed")
    print(f"\nFinal: {cleaning_stats['final_rows']:,} rows retained ({cleaning_stats['retention_rate']:.1f}%)")
    
    # Step 4: Filter by product volume
    print("\nSTEP 4: Filtering products by transaction volume...")
    print("-" * 70)
    df_filtered = filter_by_product_volume(df_cleaned, min_transactions=5)
    
    # Step 5: Calculate Elasticity
    print("\nSTEP 5: Calculating price elasticity...")
    print("-" * 70)
    elasticity_df = calculate_elasticity(df_filtered, agg_level='product',
                                         price_agg='mean', qty_agg='sum')
    print(f"Calculated elasticity for {len(elasticity_df)} products")
    
    # Step 6: Elasticity by Time Period
    print("\nSTEP 6: Analyzing elasticity by month...")
    print("-" * 70)
    try:
        elasticity_by_month = calculate_elasticity_by_time_period(df_filtered, period='Month')
        print(f"Calculated monthly elasticity trends across {elasticity_by_month['Month'].nunique()} months")
    except Exception as e:
        print(f"Note: Monthly elasticity analysis skipped ({str(e)})")
        elasticity_by_month = None
    
    # Step 7: Statistical Analysis
    print("\nSTEP 7: Computing elasticity statistics...")
    print("-" * 70)
    elasticity_stats = get_elasticity_statistics(elasticity_df)
    
    print(f"Elasticity Statistics:")
    print(f"  • Mean: {elasticity_stats['mean']:.4f}")
    print(f"  • Median: {elasticity_stats['median']:.4f}")
    print(f"  • Std Dev: {elasticity_stats['std']:.4f}")
    print(f"  • Range: {elasticity_stats['min']:.4f} to {elasticity_stats['max']:.4f}")
    print(f"\nElasticity Classification:")
    for classification, count in elasticity_stats['classifications'].items():
        pct = (count / elasticity_stats['count']) * 100
        print(f"  • {classification}: {count} products ({pct:.1f}%)")
    
    # Step 8: Price Bracket Analysis
    print("\nSTEP 8: Analyzing elasticity by price bracket...")
    print("-" * 70)
    try:
        bracket_stats = get_elasticity_by_price_bracket(df_filtered, elasticity_df, n_brackets=5)
        print("Price bracket analysis complete")
    except Exception as e:
        print(f"Note: Price bracket analysis skipped ({str(e)})")
        bracket_stats = None
    
    # Step 9: Business Insights
    print("\nSTEP 9: Generating business insights...")
    print("-" * 70)
    insights = get_elasticity_insights(elasticity_df)
    
    print(f"Overall Demand Type: {insights['elasticity_type']}")
    print(f"Elastic Products: {insights['elastic_product_percentage']:.1f}%")
    print(f"Inelastic Products: {insights['inelastic_product_percentage']:.1f}%")
    print(f"\nPricing Strategy: {insights['business_implications']['pricing_strategy']}")
    print(f"Portfolio Observation: {insights['business_implications']['portfolio_observation']}")
    
    # Step 10: Visualizations
    print("\nSTEP 10: Creating visualizations...")
    print("-" * 70)
    try:
        plot_elasticity_distribution(elasticity_df,
                                     save_path=str(output_path / 'elasticity_distribution.png'))
        plot_price_vs_quantity(elasticity_df,
                               save_path=str(output_path / 'price_vs_quantity.png'))
        plot_elasticity_classification(elasticity_df,
                                       save_path=str(output_path / 'elasticity_classification.png'))
        
        # Try to create correlation heatmap
        numeric_cols = ['Quantity_Agg', 'UnitPrice_Agg', 'Elasticity']
        plot_correlation_heatmap(elasticity_df, numeric_cols,
                                save_path=str(output_path / 'correlation_heatmap.png'))
        
        print("All visualizations created successfully")
    except Exception as e:
        print(f"Note: Some visualizations skipped ({str(e)})")
    
    # Step 11: Export Results
    print("\nSTEP 11: Exporting results...")
    print("-" * 70)
    
    # Export elasticity results
    elasticity_export = elasticity_df.copy()
    elasticity_export = elasticity_export.sort_values('Elasticity', ascending=False)
    elasticity_export.to_csv(output_path / 'elasticity_results.csv', index=False)
    print(f"✓ Saved: elasticity_results.csv ({len(elasticity_export)} products)")
    
    # Export cleaned data
    df_filtered.to_csv(output_path / 'cleaned_data.csv', index=False)
    print(f"✓ Saved: cleaned_data.csv ({len(df_filtered)} transactions)")
    
    # Export statistics
    stats_export = {
        'elasticity_statistics': {k: v for k, v in elasticity_stats.items() 
                                  if k not in ['classifications']},
        'elasticity_classifications': elasticity_stats['classifications'],
        'data_cleaning': cleaning_stats,
        'business_insights': {
            'overall_elasticity': insights['overall_elasticity'],
            'elasticity_type': insights['elasticity_type'],
            'elastic_product_percentage': insights['elastic_product_percentage'],
            'inelastic_product_percentage': insights['inelastic_product_percentage'],
            'business_implications': insights['business_implications']
        }
    }
    
    with open(output_path / 'analysis_summary.json', 'w') as f:
        json.dump(stats_export, f, indent=2)
    print(f"✓ Saved: analysis_summary.json")
    
    # Export top elastic and inelastic products
    top_elastic = elasticity_export.head(10)
    top_inelastic = elasticity_export.tail(10)
    
    top_elastic.to_csv(output_path / 'top_elastic_products.csv', index=False)
    top_inelastic.to_csv(output_path / 'top_inelastic_products.csv', index=False)
    print(f"✓ Saved: top_elastic_products.csv and top_inelastic_products.csv")
    
    # Export elasticity by month if available
    if elasticity_by_month is not None:
        elasticity_by_month.to_csv(output_path / 'elasticity_by_month.csv', index=False)
        print(f"✓ Saved: elasticity_by_month.csv")
    
    # Final Summary
    print("\n" + "="*70)
    print("ANALYSIS COMPLETE")
    print("="*70)
    print(f"\nResults saved to: {output_path.absolute()}")
    print(f"\nKey Findings:")
    print(f"  • Analyzed {len(elasticity_export)} products")
    print(f"  • From {len(df_filtered):,} transactions")
    print(f"  • Average elasticity: {elasticity_stats['mean']:.4f} ({insights['elasticity_type']})")
    print(f"  • {insights['elastic_product_percentage']:.1f}% of products show elastic demand")
    
    return {
        'elasticity_df': elasticity_df,
        'elasticity_stats': elasticity_stats,
        'insights': insights,
        'output_dir': str(output_path),
        'data_summary': initial_summary,
        'cleaning_stats': cleaning_stats
    }


if __name__ == '__main__':
    # Default data path
    DATA_PATH = 'data/Online Retail.xlsx'
    OUTPUT_DIR = 'results'
    
    # Check if file exists
    if not Path(DATA_PATH).exists():
        print(f"Error: Data file not found at {DATA_PATH}")
        print("\nPlease ensure the UCI Online Retail dataset is located at:")
        print(f"  {Path(DATA_PATH).absolute()}")
        sys.exit(1)
    
    # Run pipeline
    results = run_pipeline(DATA_PATH, OUTPUT_DIR, remove_outliers=True)
