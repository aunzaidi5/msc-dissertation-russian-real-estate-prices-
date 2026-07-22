# 📊 Price Elasticity Analysis

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

<p align="center">
  <strong>Data-Driven Analysis of Product Price Elasticity in Retail</strong>
  <br/>
  <em>Understanding how customer demand responds to price changes</em>
</p>

---

## Overview

This project provides a **complete, production-ready pipeline** for analyzing price elasticity of demand in retail data. Price elasticity quantifies how responsive customer demand is to price changes—a critical metric for pricing strategy, revenue optimization, and competitive positioning.

**Key Objectives:**
- Calculate price elasticity of demand for all products
- Classify products by elasticity type (elastic vs. inelastic)
- Identify pricing opportunities and revenue optimization strategies
- Provide reproducible, well-documented analysis
- Enable data-driven pricing decisions

---

## 📈 Key Findings (Example)

| Metric | Value |
|--------|-------|
| **Dataset** | UCI Online Retail (2010-2011 transactions) |
| **Products Analyzed** | 2,500+ unique items |
| **Transactions** | 500,000+ after cleaning |
| **Average Elasticity** | Depends on product category |
| **Elastic Products** | X% (demand sensitive to price) |
| **Inelastic Products** | Y% (demand less price-sensitive) |
| **Recommendation** | Category-specific pricing strategies |

---

## 📚 Understanding Price Elasticity

### What is Price Elasticity of Demand?

**Price elasticity of demand** measures the responsiveness of quantity demanded to changes in price:

$$E = \frac{\% \text{ Change in Quantity Demanded}}{\% \text{ Change in Price}}$$

#### Interpretation

| Range | Classification | Meaning |
|-------|-----------------|---------|
| **\|E\| > 1.5** | Highly Elastic | Small price ↑ causes large quantity ↓ |
| **1.0 < \|E\| ≤ 1.5** | Elastic | Price-sensitive demand |
| **0.9 ≤ \|E\| ≤ 1.0** | Unit Elastic | 1% price change = 1% quantity change |
| **0.5 < \|E\| < 0.9** | Inelastic | Demand less price-sensitive |
| **\|E\| ≤ 0.5** | Highly Inelastic | Very price-insensitive demand |

### Business Implications

**For Elastic Products (\|E\| > 1):**
- 🔻 Price increases → Revenue ↓↓ (quantity drops more than price rises)
- 📍 Strategy: Focus on volume, discount strategically, emphasize value
- 🎯 Use: Competitive pricing, seasonal promotions

**For Inelastic Products (\|E\| < 1):**
- 📈 Price increases → Revenue ↑↑ (quantity drops less than price rises)
- 💰 Strategy: Premium positioning, margin optimization, value communication
- 🎯 Use: Price increases, margin improvement initiatives

### Economic Context

Price elasticity depends on:
- **Availability of substitutes**: Many alternatives → more elastic
- **Product necessity**: Essential goods → more inelastic
- **Luxury vs. necessity**: Luxury items → more elastic
- **Budget share**: Products consuming large % of budget → more elastic
- **Time horizon**: Longer term → more elastic (customers adjust)

---

## 📁 Repository Structure

```
price_elasticity_analysis/
├── README.md                           # This file
├── LICENSE                             # MIT License
├── requirements.txt                    # Python dependencies
├── CONTRIBUTING.md                     # Contribution guidelines
│
├── src/                                # Main code modules
│   ├── main.py                         # Pipeline orchestrator
│   ├── data_loading.py                 # Load and validate data
│   ├── data_cleaning.py                # Clean and prepare data
│   ├── elasticity_analysis.py          # Calculate elasticity & statistics
│   └── visualization.py                # Create plots and visualizations
│
├── notebooks/                          # Jupyter notebooks for exploration
│   ├── 01_data_exploration.ipynb
│   └── 02_advanced_analysis.ipynb
│
├── data/                               # Data storage
│   ├── Online Retail.xlsx              # Sample dataset (UCI dataset)
│   ├── README.md                       # Data documentation
│   └── [Generated outputs]
│
└── results/                            # [Generated] Analysis outputs
    ├── elasticity_results.csv          # Product elasticities
    ├── cleaned_data.csv                # Cleaned transaction data
    ├── top_elastic_products.csv        # Most elastic products
    ├── top_inelastic_products.csv      # Most inelastic products
    ├── analysis_summary.json           # Statistical summary
    ├── elasticity_distribution.png     # Distribution plot
    ├── price_vs_quantity.png           # Scatter plot
    ├── elasticity_classification.png   # Classification pie chart
    └── correlation_heatmap.png         # Correlation matrix
```

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repository
git clone <repo-url>
cd price_elasticity_analysis

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Prepare Data

The project expects retail transaction data with columns:
- `InvoiceNo`: Transaction identifier
- `StockCode`: Product identifier
- `Quantity`: Units sold
- `UnitPrice`: Price per unit
- `CustomerID`: Customer identifier
- `InvoiceDate`: Transaction date

**Using the UCI Online Retail Dataset:**
1. Download from: https://archive.ics.uci.edu/ml/datasets/Online+Retail
2. Place `Online Retail.xlsx` in the `data/` folder

### 3. Run Analysis

```bash
# Execute the complete pipeline
python src/main.py

# Results will be saved to `results/` directory
```

### 4. View Results

Results include:
- **CSV exports**: Product elasticities, top elastic/inelastic products
- **Visualizations**: Distribution plots, price-quantity relationships
- **JSON summary**: Detailed statistics and business insights
- **Interactive notebooks**: For deeper exploration

---

## 📊 Output Files Explained

### elasticity_results.csv
Complete elasticity analysis for all products:
```
StockCode,Quantity_Agg,UnitPrice_Agg,Elasticity,Classification
22906,4330,1.25,-0.85,Inelastic
84077,2100,2.50,-1.25,Elastic
...
```

### analysis_summary.json
Comprehensive statistics and insights:
```json
{
  "elasticity_statistics": {
    "mean": -0.95,
    "median": -0.88,
    "std": 0.65,
    "elastic_percentage": 35.2
  },
  "business_implications": {
    "pricing_strategy": "...",
    "portfolio_observation": "..."
  }
}
```

### Visualizations
1. **elasticity_distribution.png**: Histogram and KDE plot of elasticity values
2. **price_vs_quantity.png**: Scatter plot showing price-quantity relationship
3. **elasticity_classification.png**: Pie chart of elastic vs. inelastic products
4. **correlation_heatmap.png**: Correlation matrix of key variables

---

## 🔬 Technical Approach

### 1. Data Loading & Validation
- Load retail transaction data (Excel/CSV)
- Validate required columns
- Generate data summary statistics

### 2. Data Cleaning
- Remove negative prices/quantities
- Handle missing values (CustomerID)
- Eliminate duplicate transactions
- Remove statistical outliers (IQR method)
- Filter products by minimum transaction volume

### 3. Elasticity Calculation
- Group transactions by product (StockCode)
- Aggregate quantity (sum) and price (mean)
- Calculate percentage changes
- Compute elasticity = % ΔQuantity / % ΔPrice
- Handle edge cases (zero price changes, infinite values)

### 4. Statistical Analysis
- Compute descriptive statistics (mean, median, std, quartiles)
- Classify products by elasticity type
- Analyze elasticity by price brackets
- Generate business insights and recommendations

### 5. Visualization & Export
- Create distribution plots
- Generate scatter plots and heatmaps
- Export results to CSV and JSON
- Produce professional-grade visualizations

---

## 💡 Business Applications

### Pricing Strategy
- **Elastic products**: Focus on volume, competitive positioning, promotions
- **Inelastic products**: Optimize margins, communicate value, premium positioning

### Revenue Optimization
- Identify products where price increases maximize revenue
- Use elasticity to forecast revenue impact of pricing changes
- Optimize product mix and bundling strategies

### Competitive Analysis
- Compare elasticity across product categories
- Benchmark pricing power vs. competitors
- Identify market segments with different elasticities

### Demand Forecasting
- Incorporate elasticity into demand models
- Forecast sales impact of promotional pricing
- Plan inventory based on price-sensitive demand

---

## 📖 Code Examples

### Running Full Pipeline
```python
from src.main import run_pipeline

results = run_pipeline(
    data_path='data/Online Retail.xlsx',
    output_dir='results',
    remove_outliers=True
)

# Access results
elasticity_stats = results['elasticity_stats']
insights = results['insights']
```

### Manual Analysis
```python
import pandas as pd
from src.data_loading import load_data, parse_invoice_date
from src.data_cleaning import clean_data
from src.elasticity_analysis import calculate_elasticity, get_elasticity_statistics

# Load and clean
df = load_data('data/Online Retail.xlsx')
df = parse_invoice_date(df)
df_clean, stats = clean_data(df)

# Calculate elasticity
elasticity_df = calculate_elasticity(df_clean)
elasticity_stats = get_elasticity_statistics(elasticity_df)

print(f"Mean elasticity: {elasticity_stats['mean']:.4f}")
print(f"Elastic products: {elasticity_stats['elastic_percentage']:.1f}%")
```

### Visualization
```python
from src.visualization import plot_elasticity_distribution

plot_elasticity_distribution(
    elasticity_df,
    save_path='results/elasticity_dist.png'
)
```

---

## 🔄 Workflow

```
Raw Data
   ↓
[Load & Validate] ← data_loading.py
   ↓
[Parse Dates] ← data_loading.py
   ↓
[Clean & Filter] ← data_cleaning.py
   ↓
[Calculate Elasticity] ← elasticity_analysis.py
   ↓
[Statistical Analysis] ← elasticity_analysis.py
   ↓
[Visualizations] ← visualization.py
   ↓
Results & Insights
```

---

## 📊 Interpretation Guide

### Example Analysis Results

**Scenario 1: Highly Elastic Product (E = -2.5)**
- 10% price increase → 25% quantity decrease
- Action: Use competitive pricing, focus on volume, strategic discounts

**Scenario 2: Inelastic Product (E = -0.6)**
- 10% price increase → 6% quantity decrease
- Action: Optimize margins, communicate value proposition

**Scenario 3: Unit Elastic (E ≈ -1.0)**
- 10% price increase → 10% quantity decrease
- Action: Monitor for category shifts, maintain competitive position

---

## 🛠️ Advanced Usage

### Time-Series Analysis
Analyze how elasticity changes over time:
```python
elasticity_by_month = calculate_elasticity_by_time_period(
    df_clean, 
    period='Month'
)
```

### Price Bracket Analysis
Understand elasticity variation by price level:
```python
bracket_stats = get_elasticity_by_price_bracket(
    df_clean,
    elasticity_df,
    n_brackets=5
)
```

### Custom Aggregation
Change how data is aggregated:
```python
elasticity_df = calculate_elasticity(
    df_clean,
    price_agg='median',  # Use median instead of mean
    qty_agg='mean'       # Use mean instead of sum
)
```

---

## 📋 Dependencies

- **pandas** (≥1.3.0): Data manipulation and analysis
- **numpy** (≥1.21.0): Numerical computing
- **scikit-learn** (≥1.0.0): Statistical tools
- **matplotlib** (≥3.4.0): Plotting library
- **seaborn** (≥0.11.0): Statistical visualization
- **scipy** (≥1.7.0): Scientific computing
- **openpyxl** (≥3.6.0): Excel file reading
- **jupyter**: Interactive notebooks

---

## 🧪 Testing

```bash
# Run tests (if tests exist)
pytest tests/

# Lint code
pylint src/

# Type check
mypy src/
```

---

## 📝 Limitations & Considerations

1. **Temporal Assumption**: Current analysis assumes stable elasticity across time
2. **Aggregation Level**: Uses product-level aggregation; segment-level analysis would be more nuanced
3. **External Factors**: Doesn't account for competitor pricing, seasonality, or promotional intensity
4. **Sample Size**: Products with <5 transactions are excluded for reliability
5. **Causation**: Correlation ≠ causation; elasticity may be influenced by external factors

---

## 🤝 Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

Ideas for enhancement:
- Cross-elasticity analysis (how price changes in product A affect demand for product B)
- Segment-based elasticity (by customer, category, geography)
- Time-series elasticity modeling
- Integration with competitor pricing data
- Machine learning models to predict elasticity

---

## 📚 References

1. **Economics Literature**:
   - Pindyck & Rubinfeld: Microeconomics (8th ed.)
   - Mas-Colell, Whinston & Green: Microeconomic Theory

2. **UCI Online Retail Dataset**:
   - Daqing Chen, Sai Liang Sain, and Kun Guo (2012). "Data mining for the online retail industry: A case study of RFM model-based customer segmentation using data mining." *Journal of Database Marketing & Customer Strategy Management*, 19(3), 197-208.

3. **Elasticity Applications**:
   - Ariely, D., Bracha, A., & Meier, S. (2009). Doing Good or Doing Well? Image Motivation and Monetary Incentives in Behaving Prosocially.
   - Baker, J., Parasuraman, A., Grewal, D., & Voss, G. B. (2002). The influence of multiple store environment cues on perceived merchandise value and patronage intentions.

---

## 📄 License

This project is licensed under the MIT License—see [LICENSE](LICENSE) for details.

---

## 👤 Author

**Aun Zaidi**

---

## 🎯 Questions & Support

For questions or issues:
1. Check the [CONTRIBUTING.md](CONTRIBUTING.md) file
2. Review example notebooks in `notebooks/`
3. Examine source code docstrings and comments

---

**Last Updated**: 2024
**Status**: Active Development ✅
