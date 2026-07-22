"""
Main Pipeline Orchestrator
==========================

Runs the complete ML pipeline:
1. Data Cleaning
2. EDA
3. Model Training
4. Results Summary

Usage:
    python main.py
"""

import sys
import os

def run_pipeline():
    print("\n" + "=" * 70)
    print("RUSSIAN REAL ESTATE PRICE PREDICTION PIPELINE")
    print("=" * 70)
    
    # Change to notebooks directory to run scripts
    notebook_dir = os.path.join(os.path.dirname(__file__), '../notebooks')
    
    print("\n[PHASE 1] Running data cleaning...")
    os.system(f"cd {notebook_dir} && python 01_data_cleaning.py")
    
    print("\n[PHASE 2] Running model training...")
    os.system(f"cd {notebook_dir} && python 03_model_training.py")
    
    print("\n" + "=" * 70)
    print("PIPELINE COMPLETE ✓")
    print("=" * 70)
    print("\nOutputs:")
    print("  - Cleaned data: data/real_estate_cleaned.csv")
    print("  - Model metrics: data/model_metrics.json")
    print("\nFor full EDA analysis, see notebooks/02_eda_summary.md")

if __name__ == '__main__':
    run_pipeline()
