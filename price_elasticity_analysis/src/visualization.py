"""
Visualization Module
====================
Creates professional visualizations for price elasticity analysis.

Includes plots for elasticity distribution, price-quantity relationships,
statistical summaries, and time-series analysis.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Optional, Tuple
from pathlib import Path


# Set style for professional appearance
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10


def plot_elasticity_distribution(elasticity_df: pd.DataFrame,
                                  save_path: Optional[str] = None) -> None:
    """
    Create histogram and KDE plot of elasticity distribution.
    
    Parameters
    ----------
    elasticity_df : pd.DataFrame
        Dataframe with 'Elasticity' column
    save_path : str, optional
        Path to save the figure
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    elasticity = elasticity_df['Elasticity']
    
    # Histogram
    axes[0].hist(elasticity, bins=50, edgecolor='black', alpha=0.7, color='steelblue')
    axes[0].axvline(elasticity.mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {elasticity.mean():.2f}')
    axes[0].axvline(elasticity.median(), color='green', linestyle='--', linewidth=2, label=f'Median: {elasticity.median():.2f}')
    axes[0].set_xlabel('Price Elasticity', fontsize=11, fontweight='bold')
    axes[0].set_ylabel('Frequency', fontsize=11, fontweight='bold')
    axes[0].set_title('Distribution of Price Elasticity', fontsize=12, fontweight='bold')
    axes[0].legend()
    axes[0].grid(alpha=0.3)
    
    # KDE plot
    elasticity.plot(kind='kde', ax=axes[1], color='steelblue', linewidth=2)
    axes[1].axvline(elasticity.mean(), color='red', linestyle='--', linewidth=2, label='Mean')
    axes[1].axvline(elasticity.median(), color='green', linestyle='--', linewidth=2, label='Median')
    axes[1].axvline(1.0, color='orange', linestyle=':', linewidth=2, label='Elastic Threshold')
    axes[1].set_xlabel('Price Elasticity', fontsize=11, fontweight='bold')
    axes[1].set_ylabel('Density', fontsize=11, fontweight='bold')
    axes[1].set_title('Kernel Density Estimate', fontsize=12, fontweight='bold')
    axes[1].legend()
    axes[1].grid(alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved: {save_path}")
    
    plt.show()


def plot_price_vs_quantity(elasticity_df: pd.DataFrame,
                            save_path: Optional[str] = None) -> None:
    """
    Create scatter plot of price vs quantity with elasticity indicated by color.
    
    Parameters
    ----------
    elasticity_df : pd.DataFrame
        Dataframe with 'UnitPrice_Agg', 'Quantity_Agg', 'Elasticity' columns
    save_path : str, optional
        Path to save the figure
    """
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Create scatter plot with elasticity as color
    scatter = ax.scatter(elasticity_df['UnitPrice_Agg'],
                        elasticity_df['Quantity_Agg'],
                        c=elasticity_df['Elasticity'],
                        s=100,
                        alpha=0.6,
                        cmap='RdYlGn_r',
                        edgecolors='black',
                        linewidth=0.5)
    
    ax.set_xlabel('Unit Price (£)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Quantity (Units)', fontsize=11, fontweight='bold')
    ax.set_title('Price vs Quantity (colored by Elasticity)', fontsize=12, fontweight='bold')
    ax.grid(alpha=0.3)
    
    # Add colorbar
    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label('Price Elasticity', fontsize=11, fontweight='bold')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved: {save_path}")
    
    plt.show()


def plot_elasticity_by_price_bracket(bracket_stats: pd.DataFrame,
                                      save_path: Optional[str] = None) -> None:
    """
    Create bar plot of elasticity by price brackets.
    
    Parameters
    ----------
    bracket_stats : pd.DataFrame
        Output from elasticity_analysis.get_elasticity_by_price_bracket()
    save_path : str, optional
        Path to save the figure
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Extract elasticity mean by bracket
    elasticity_means = bracket_stats[('Elasticity', 'mean')].values
    brackets = bracket_stats.index.astype(str)
    
    colors = ['red' if x > 1 else 'green' for x in elasticity_means]
    
    bars = ax.bar(brackets, elasticity_means, color=colors, alpha=0.7, edgecolor='black')
    ax.axhline(y=1.0, color='orange', linestyle='--', linewidth=2, label='Elastic Threshold')
    
    ax.set_xlabel('Price Bracket', fontsize=11, fontweight='bold')
    ax.set_ylabel('Average Elasticity', fontsize=11, fontweight='bold')
    ax.set_title('Price Elasticity by Price Bracket', fontsize=12, fontweight='bold')
    ax.grid(alpha=0.3, axis='y')
    ax.legend()
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.2f}',
                ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved: {save_path}")
    
    plt.show()


def plot_elasticity_classification(elasticity_df: pd.DataFrame,
                                    save_path: Optional[str] = None) -> None:
    """
    Create pie chart showing distribution of elasticity classifications.
    
    Parameters
    ----------
    elasticity_df : pd.DataFrame
        Dataframe with 'Elasticity' column
    save_path : str, optional
        Path to save the figure
    """
    from elasticity_analysis import classify_elasticity
    
    classifications = elasticity_df['Elasticity'].apply(classify_elasticity).value_counts()
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    colors = ['#ff6b6b', '#ff9999', '#ffd700', '#99ccff', '#4444ff']
    explode = [0.05 if i == 0 else 0 for i in range(len(classifications))]
    
    wedges, texts, autotexts = ax.pie(classifications.values,
                                       labels=classifications.index,
                                       autopct='%1.1f%%',
                                       startangle=90,
                                       colors=colors[:len(classifications)],
                                       explode=explode,
                                       textprops={'fontsize': 10, 'fontweight': 'bold'})
    
    ax.set_title('Distribution of Elasticity Classifications', fontsize=12, fontweight='bold', pad=20)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved: {save_path}")
    
    plt.show()


def plot_correlation_heatmap(df: pd.DataFrame, numeric_cols: list,
                              save_path: Optional[str] = None) -> None:
    """
    Create correlation heatmap for numeric columns.
    
    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe
    numeric_cols : list
        List of numeric column names to include
    save_path : str, optional
        Path to save the figure
    """
    fig, ax = plt.subplots(figsize=(10, 8))
    
    correlation = df[numeric_cols].corr()
    
    sns.heatmap(correlation, annot=True, fmt='.2f', cmap='coolwarm',
                center=0, ax=ax, cbar_kws={'label': 'Correlation'},
                square=True, linewidths=0.5)
    
    ax.set_title('Correlation Matrix - Key Variables', fontsize=12, fontweight='bold', pad=20)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved: {save_path}")
    
    plt.show()


def plot_elasticity_by_month(elasticity_by_month: pd.DataFrame,
                              save_path: Optional[str] = None) -> None:
    """
    Create line plot showing elasticity trends over months.
    
    Parameters
    ----------
    elasticity_by_month : pd.DataFrame
        Dataframe with Month column and elasticity values
    save_path : str, optional
        Path to save the figure
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    
    monthly_stats = elasticity_by_month.groupby('Month')['Elasticity'].agg(['mean', 'std', 'count'])
    
    ax.plot(monthly_stats.index, monthly_stats['mean'], marker='o', linewidth=2,
            markersize=8, color='steelblue', label='Mean Elasticity')
    
    ax.fill_between(monthly_stats.index,
                    monthly_stats['mean'] - monthly_stats['std'],
                    monthly_stats['mean'] + monthly_stats['std'],
                    alpha=0.3, color='steelblue', label='±1 Std Dev')
    
    ax.axhline(y=1.0, color='orange', linestyle='--', linewidth=2, label='Elastic Threshold')
    
    ax.set_xlabel('Month', fontsize=11, fontweight='bold')
    ax.set_ylabel('Average Elasticity', fontsize=11, fontweight='bold')
    ax.set_title('Price Elasticity Trends Over Time', fontsize=12, fontweight='bold')
    ax.legend()
    ax.grid(alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved: {save_path}")
    
    plt.show()


def create_summary_report(elasticity_df: pd.DataFrame, output_dir: str = 'results') -> None:
    """
    Create a comprehensive summary report with all visualizations.
    
    Parameters
    ----------
    elasticity_df : pd.DataFrame
        Dataframe with elasticity calculations
    output_dir : str
        Directory to save all plots
    """
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    print(f"Creating visualizations in {output_dir}...")
    
    plot_elasticity_distribution(elasticity_df,
                                  save_path=str(output_path / 'elasticity_distribution.png'))
    plot_price_vs_quantity(elasticity_df,
                            save_path=str(output_path / 'price_vs_quantity.png'))
    plot_elasticity_classification(elasticity_df,
                                    save_path=str(output_path / 'elasticity_classification.png'))
    
    print(f"Summary report created in {output_dir}/")
