# Exploratory Data Analysis (EDA)

## Dataset Overview
- **Records**: ~11,000+ real estate listings
- **Features**: Location, property type, building type, floor, area, date, time, price
- **Target**: Price (Million RUB)

## Data Distribution
- **Price**: Highly skewed; outliers removed using IQR method
- **Building Type**: Panel, Monolithic, Brick, Blocky, Wooden, Other
- **Object Type**: Secondary Real Estate vs. New Building

## Key Features
1. **Location** (city/region) — strongest price predictor
2. **Living Area** — strong positive correlation with price
3. **Building Type** — material affects value
4. **Floor Number** — affects price (ground vs. high floors)
5. **Year of Construction** — newer buildings command premium

## Data Quality
- Missing values: minimal after cleaning
- Outliers: removed (prices > Q3 + 1.5*IQR)
- Invalid prices: removed (price <= 0)

See full EDA in the Jupyter notebook.
