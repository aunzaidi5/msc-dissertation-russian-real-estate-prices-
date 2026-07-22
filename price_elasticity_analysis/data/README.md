# Data Documentation

## UCI Online Retail Dataset

This project uses the **UCI Online Retail Dataset**, a well-known dataset in machine learning and e-commerce analytics.

### Dataset Overview

| Property | Value |
|----------|-------|
| **Source** | UCI Machine Learning Repository |
| **Time Period** | December 2010 – December 2011 |
| **Transactions** | 500,000+ records |
| **Products** | 4,000+ unique items |
| **Customers** | 30,000+ |
| **Geography** | Primarily UK-based online retail |

### Downloading the Dataset

1. Visit: https://archive.ics.uci.edu/ml/datasets/Online+Retail
2. Download: `Online Retail.xlsx` or `Online Retail II.xlsx`
3. Place in: `data/Online Retail.xlsx`

### Dataset Structure

The raw dataset contains the following columns:

| Column | Type | Description |
|--------|------|-------------|
| **InvoiceNo** | String | Transaction identifier (6-digit + letter prefix) |
| **StockCode** | String | Product identifier |
| **Description** | String | Product name/description |
| **Quantity** | Integer | Units sold in transaction |
| **InvoiceDate** | DateTime | Date and time of transaction |
| **UnitPrice** | Float | Price per unit (£ Sterling) |
| **CustomerID** | String | Customer identifier |
| **Country** | String | Country of delivery |

### Data Quality Notes

**Known Issues**:
- Negative quantities: Represent cancelled/returned orders
- Negative prices: Associated with credit notes or refunds
- Missing CustomerID: Online customers with no account
- Outliers: Some extreme prices/quantities for bulk orders

**Cleaning Steps Applied**:
- Remove negative quantities and prices
- Remove rows with missing CustomerID
- Remove duplicate transactions
- Remove statistical outliers (IQR method)
- Filter products with <5 transactions

### Sample Statistics (After Cleaning)

```
Total Transactions:    ~500,000
Total Products:        ~2,500
Date Range:            2010-12-01 to 2011-12-09
Price Range:           £0.01 - £13,500
Quantity Range:        1 - 50,000 units
Unique Customers:      ~4,300
```

### Data Usage Rights

The UCI Online Retail dataset is publicly available for research and educational purposes. Attribution should be given to:

**Daqing Chen, Sai Liang Sain, and Kun Guo (2012).** "Data mining for the online retail industry: A case study of RFM model-based customer segmentation using data mining." *Journal of Database Marketing & Customer Strategy Management*, 19(3), 197-208.

### Citation

```bibtex
@article{chen2012data,
  title={Data mining for the online retail industry: A case study of RFM model-based customer segmentation using data mining},
  author={Chen, Daqing and Sain, Sai Liang and Guo, Kun},
  journal={Journal of Database Marketing \& Customer Strategy Management},
  volume={19},
  number={3},
  pages={197--208},
  year={2012}
}
```

### Generated Data Files

After running the analysis, the following files are created:

| File | Description |
|------|-------------|
| `cleaned_data.csv` | Cleaned transaction data used for analysis |
| `elasticity_results.csv` | Calculated elasticity for all products |
| `top_elastic_products.csv` | Top 10 most elastic products |
| `top_inelastic_products.csv` | Top 10 most inelastic products |
| `analysis_summary.json` | Statistical summary and insights |

### Privacy & Ethics

- The dataset contains anonymized customer IDs (not personal information)
- No personal data is exposed
- Analysis is purely statistical
- Findings can be used for business intelligence and pricing optimization

### Getting Started

```bash
# Download dataset from UCI Repository
# Place Online Retail.xlsx in data/ folder

# Run analysis
python src/main.py

# Results saved to results/
```

---

**Last Updated**: 2024
**Dataset Version**: Online Retail I (1.0)
