# 🚀 Quick Start Guide

Get up and running with price elasticity analysis in 5 minutes!

## Installation (2 min)

```bash
# 1. Clone and navigate
git clone <repo-url>
cd price_elasticity_analysis

# 2. Setup Python environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

## Get Data (1 min)

The project uses the UCI Online Retail dataset:

```bash
# Option A: Download manually
# 1. Visit: https://archive.ics.uci.edu/ml/datasets/Online+Retail
# 2. Download: Online Retail.xlsx
# 3. Place in: data/Online Retail.xlsx

# Option B: Use curl (if available)
curl -O "https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx"
mv "Online Retail.xlsx" data/
```

## Run Analysis (2 min)

```bash
# Execute the complete pipeline
python src/main.py

# ✨ Results will be saved to results/
```

## View Results

After running, check:

- **`results/elasticity_results.csv`** - Product elasticities
- **`results/elasticity_distribution.png`** - Visualization
- **`results/analysis_summary.json`** - Statistics and insights
- **`results/top_elastic_products.csv`** - Most price-sensitive products
- **`results/top_inelastic_products.csv`** - Least price-sensitive products

## Example Output

```
PRICE ELASTICITY ANALYSIS PIPELINE
================================================================================

STEP 1: Loading data...
Loaded 500,521 transactions with 8 columns
Price range: £0.01 - £13,541.33
Quantity range: -80,995 - 80,995 units

STEP 3: Cleaning data...
  • Remove negative values: 10,527 rows removed
  • Remove missing values: 1,454 rows removed
  • Remove duplicates: 25 rows removed

ANALYSIS COMPLETE
================================================================================
Results saved to: results/
Key Findings:
  • Analyzed 2,156 products
  • From 500,000 transactions
  • Average elasticity: -1.02 (Elastic)
  • 52.3% of products show elastic demand
```

## Next Steps

### 1. Explore Data
```bash
jupyter notebook
# Open notebooks/01_data_exploration.ipynb
```

### 2. Understand Results
- Read `README.md` for elasticity theory
- Check `data/README.md` for dataset info
- Review plots in `results/`

### 3. Customize Analysis
Edit `src/main.py`:
```python
# Change outlier removal
results = run_pipeline(..., remove_outliers=False)

# Change aggregation method
elasticity_df = calculate_elasticity(df, price_agg='median')
```

### 4. Analyze Specific Products
```python
import pandas as pd

# Load results
elasticity_df = pd.read_csv('results/elasticity_results.csv')

# Find highly elastic products
elastic = elasticity_df[elasticity_df['Elasticity'].abs() > 1.5]
print(elastic[['StockCode', 'Elasticity', 'UnitPrice_Agg']])
```

## Troubleshooting

### "Data file not found"
```bash
# Ensure file exists and is in correct location
ls -la data/
# File should be: data/Online Retail.xlsx
```

### "Module not found" error
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Or install specific package
pip install pandas numpy matplotlib seaborn
```

### Out of memory
```python
# Process data in chunks (edit src/main.py)
# Or use a sample of data:
df = load_data('data/Online Retail.xlsx').head(50000)
```

## Project Structure

```
price_elasticity_analysis/
├── README.md              # Full documentation
├── QUICK_START.md         # This file
├── requirements.txt       # Python packages
│
├── src/                   # Main code
│   ├── main.py           # Run this
│   └── *.py              # Helper modules
│
├── data/                  # Input data
│   └── Online Retail.xlsx # Download here
│
└── results/              # [Generated] Output
    ├── elasticity_results.csv
    ├── *.png
    └── analysis_summary.json
```

## Key Concepts

**Price Elasticity Formula:**
```
Elasticity = (% Change in Quantity) / (% Change in Price)
```

**Classification:**
- **Elastic (|E| > 1)**: Price-sensitive. Increase price → Revenue ↓
- **Inelastic (|E| < 1)**: Not price-sensitive. Increase price → Revenue ↑

## Common Questions

**Q: What if I have my own data?**
A: Replace `data/Online Retail.xlsx` with your CSV/Excel file. Must have columns:
- InvoiceNo, StockCode, Quantity, UnitPrice, CustomerID, InvoiceDate

**Q: Can I run this on Windows?**
A: Yes! Use `python` instead of `python3` and `venv\Scripts\activate` for activation.

**Q: How do I interpret negative elasticity?**
A: All values are negative (inverse price-quantity relationship). Use absolute value for classification.

**Q: How long does analysis take?**
A: ~30 seconds for full pipeline on 500K transactions (CPU-dependent)

## Need Help?

1. Check `README.md` for detailed documentation
2. Review `CONTRIBUTING.md` for development guidelines
3. See example notebook: `notebooks/01_data_exploration.ipynb`
4. Examine function docstrings in `src/*.py`

---

**Happy analyzing! 📊**
