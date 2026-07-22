<!-- project-badges -->
[![CI](https://github.com/aunzaidi5/msc-dissertation-russian-real-estate-prices-/actions/workflows/ci.yml/badge.svg)](https://github.com/aunzaidi5/msc-dissertation-russian-real-estate-prices-/actions) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

<p align="center">
  <strong>🏘️ Russian Real Estate Price Prediction</strong>
  <br/>
  <em>ML-driven analysis and forecasting of residential property prices in Russia</em>
</p>

# 🏘️ MSc Dissertation — Russian Real Estate Price Prediction

## Overview

This repository contains a complete, reproducible machine learning project that analyzes and predicts Russian residential real estate prices. The project uses a **modular Python pipeline** for easy understanding, reuse, and extension.

**Key Objectives:**
- Identify the strongest predictors of property prices (location, size, building type, floor, etc.)
- Build and compare ML models (Random Forest, etc.) for accurate price forecasting
- Provide reproducible, well-documented code and analyses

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
├── README.md                              # This file
├── LICENSE                                # MIT License
├── requirements.txt                       # Python dependencies
│
├── data/
│   ├── real_estate_data.csv              # Raw/sample dataset
│   ├── real_estate_cleaned.csv           # [Generated] Cleaned data
│   └── model_metrics.json                # [Generated] Model performance metrics
│
├── src/
│   ├── main.py                           # Pipeline orchestrator
│   └── data_utils.py                     # Reusable data cleaning functions
│
├── notebooks/
│   ├── Dissertation.ipynb                # Original full analysis notebook
│   ├── 01_data_cleaning.py              # Data validation & preprocessing script
│   ├── 02_eda_summary.md                # EDA documentation
│   └── 03_model_training.py             # Model training & evaluation script
│
└── .github/
    └── workflows/ci.yml                  # GitHub Actions CI
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)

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
```

### Running the Pipeline

#### Option A: Run the complete pipeline
```bash
python src/main.py
```

This will:
1. Clean and preprocess the raw dataset
2. Train a Random Forest model
3. Evaluate and save metrics

#### Option B: Run individual steps

**Step 1: Data Cleaning**
```bash
cd notebooks
python 01_data_cleaning.py
```
- Loads `data/real_estate_data.csv`
- Validates prices, encodes categories, removes outliers
- Outputs: `data/real_estate_cleaned.csv`

**Step 2: Model Training**
```bash
python 03_model_training.py
```
- Trains Random Forest on cleaned data
- Computes R², MAE, RMSE
- Outputs: `data/model_metrics.json`

**Step 3: Full EDA (Jupyter)**
```bash
jupyter lab Dissertation.ipynb
```
- Interactive exploration and visualisations

---

## 🔧 Code Structure & Connections

### `src/data_utils.py`
Reusable utility functions used by multiple scripts:
- `load_data()` — Load CSV
- `validate_prices()` — Remove invalid prices
- `encode_categorical()` — Encode building/object types
- `convert_datetime()` — Parse date/time columns
- `normalize_price()` — Scale prices
- `remove_outliers()` — IQR-based outlier detection
- `get_summary_stats()` — Print dataset statistics

**Used by:** `notebooks/01_data_cleaning.py` and `notebooks/03_model_training.py`

### `notebooks/01_data_cleaning.py`
Complete data cleaning pipeline:
1. Loads raw data
2. Validates prices (removes price ≤ 0)
3. Encodes categorical variables
4. Converts date/time to datetime type
5. Normalizes prices
6. Removes outliers using IQR method
7. Saves cleaned CSV

**Output:** `data/real_estate_cleaned.csv`

### `notebooks/03_model_training.py`
Model training and evaluation:
1. Loads cleaned dataset
2. Selects features and target
3. Splits into train/test (80/20)
4. Trains Random Forest Regressor
5. Computes R², MAE, RMSE
6. Ranks features by importance
7. Saves metrics to JSON

**Output:** `data/model_metrics.json`

### `src/main.py`
Orchestrator that runs the complete pipeline end-to-end.

---

## 📈 Technologies & Libraries

| Tool | Purpose |
|------|---------|
| **Python 3.8+** | Core language |
| **pandas** | Data manipulation and analysis |
| **scikit-learn** | ML models and evaluation metrics |
| **numpy** | Numerical computing |
| **matplotlib / seaborn** | Visualisations |
| **Jupyter** | Interactive analysis and reporting |

---

## 📖 How to Use This Repo

### For Learning
- Start with `README.md` for overview
- Run `notebooks/01_data_cleaning.py` to understand data preprocessing
- Read `notebooks/02_eda_summary.md` for EDA insights
- Run `notebooks/03_model_training.py` to see model training
- Explore `Dissertation.ipynb` for detailed analysis

### For Reproducibility
- Replace `data/real_estate_data.csv` with your own dataset
- Adjust feature encoding in `src/data_utils.py` if needed
- Run `python src/main.py` to train models
- All outputs go to `data/`

### For Extending
- Add new preprocessing steps to `src/data_utils.py`
- Create `04_advanced_analysis.py` for additional analysis
- Modify hyperparameters in `notebooks/03_model_training.py`

### For Recruiters & Collaborators
- See `notebooks/01_data_cleaning.py` for clean, readable code
- View `notebooks/03_model_training.py` for ML implementation
- Results are saved to `data/model_metrics.json`
- Original full analysis in `Dissertation.ipynb`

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

## 📥 Dataset

This project uses the **Russia Real Estate Dataset** from Kaggle:

- **Source:** [mrdaniilak/russia-real-estate-20182021](https://www.kaggle.com/datasets/mrdaniilak/russia-real-estate-20182021)
- **Records:** ~11,000+ residential properties
- **Period:** 2018–2021
- **Attribution:** Daniil Aksyonov

To use this project with the real dataset:
1. Download from the Kaggle link above
2. Place CSV files in the `data/` folder
3. See `data/README.md` for detailed instructions

