<!-- project-badges -->
[![CI](https://github.com/aunzaidi5/msc-dissertation-russian-real-estate-prices-/actions/workflows/ci.yml/badge.svg)](https://github.com/aunzaidi5/msc-dissertation-russian-real-estate-prices-/actions) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

<p align="center">
  <strong>🏘️ Russian Real Estate Price Prediction</strong>
  <br/>
  <em>ML-driven analysis and forecasting of residential property prices in Russia</em>
</p>

# 🏘️ MSc Dissertation — Russian Real Estate Price Prediction

## Overview

This repository contains a complete, reproducible machine learning project that analyzes and predicts Russian residential real estate prices. The project combines data exploration, feature engineering, and ensemble learning to build interpretable price prediction models.

**Key Objectives:**
- Identify the strongest predictors of property prices (location, size, building type, floor, etc.)
- Build and compare ML models (Random Forest, etc.) for accurate price forecasting
- Provide reproducible analysis pipelines and visualisations used in the dissertation

---

## 📊 Key Findings

| Aspect | Result |
|--------|--------|
| **Dataset** | Russian real estate listings (cleaned, validated) |
| **Top Predictors** | Location (city/region), living area, building type, floor, year of construction |
| **Model** | Random Forest Regressor with hyperparameter tuning |
| **Accuracy** | R², MAE, RMSE scores computed on held-out test set |
| **Key Insight** | Building material and neighbourhood are critical for price estimation |

---

## 📁 Repository Structure

```
.
├── README.md                          # This file
├── LICENSE                            # MIT License
├── notebooks/
│   └── Dissertation.ipynb            # Full analysis: EDA, modelling, evaluation
├── data/
│   └── [real_estate_data.csv]        # Russian real estate dataset
└── src/
    └── [utility scripts and helpers]
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Jupyter Lab or Notebook
- Dependencies: pandas, scikit-learn, numpy, matplotlib, seaborn

### Installation & Setup

```bash
# 1. Clone the repository
git clone https://github.com/aunzaidi5/msc-dissertation-russian-real-estate-prices-.git
cd msc-dissertation-russian-real-estate-prices-

# 2. Create a virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch Jupyter and open the notebook
jupyter lab notebooks/Dissertation.ipynb
```

### Workflow

The notebook walks through a complete ML pipeline:

1. **Data Loading & Cleaning** — Load CSV, handle missing values, filter outliers (e.g., invalid prices)
2. **Exploratory Data Analysis (EDA)** — Summary stats, visualisations, missing value analysis
3. **Feature Engineering** — Encoding categorical variables (building type, object type), scaling
4. **Train/Test Split** — Stratified split for robust evaluation
5. **Model Training** — Random Forest with grid search for hyperparameter tuning
6. **Model Evaluation** — R², MAE, RMSE, feature importance plots
7. **Interpretation** — Feature importance and price prediction examples

---

## 📈 Results & Visualisations

All figures and detailed results are in the notebook. Key outputs include:
- **Feature Importance** — Which factors drive price the most
- **Residual Plots** — Model performance diagnostics
- **Price Distribution** — Before and after cleaning
- **Prediction Examples** — Real and predicted prices side-by-side

---

## 🔧 Technologies & Libraries

| Tool | Purpose |
|------|---------|
| **Python 3** | Core language |
| **pandas** | Data manipulation and analysis |
| **scikit-learn** | ML models and evaluation metrics |
| **numpy** | Numerical computing |
| **matplotlib / seaborn** | Visualisations |
| **Jupyter** | Interactive analysis and reporting |

---

## 📖 How to Use This Repo

### For Learning
- Read the notebook end-to-end for a full walkthrough of ML workflow.
- Modify model parameters and re-run cells to experiment.

### For Reproducibility
- Use the notebook as a template for similar real estate datasets.
- Adapt feature engineering steps for other markets.

### For Recruiters & Collaborators
- See `notebooks/` for the complete analysis and reproducible code.
- The notebook is fully self-contained; no external setup required beyond Python.

---

## 🤝 Contributing

Found an issue or have a suggestion? Open an issue or pull request:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-idea`)
3. Commit your changes (`git commit -m 'Add your feature'`)
4. Push to the branch (`git push origin feature/your-idea`)
5. Open a pull request

---

## 📄 License

This project is released under the **MIT License**. See [LICENSE](./LICENSE) for details.

---

## 👤 Author

**aunzaidi5** — MSc Dissertation Project

---

## 🎓 Citation

If you use this project in your research, please cite:
```
@misc{russian_realestate_2024,
  author = {aunzaidi5},
  title = {MSc Dissertation: Russian Real Estate Price Prediction},
  year = {2024},
  url = {https://github.com/aunzaidi5/msc-dissertation-russian-real-estate-prices-}
}
```

---

**Happy exploring! 📊🔍**
