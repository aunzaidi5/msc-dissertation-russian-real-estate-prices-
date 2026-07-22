<!-- project-badges -->
[![CI](https://github.com/aunzaidi5/msc-dissertation-russian-real-estate-prices-/actions/workflows/ci.yml/badge.svg)](https://github.com/aunzaidi5/msc-dissertation-russian-real-estate-prices-/actions) [![📄 License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/2/2c/Rotating_earth_%28large%29.gif" alt="animated" width="300"/>
</p>


# MSc Dissertation — Russian Real Estate Prices

# MSc Dissertation — Russian Real Estate Prices

This repository contains the MSc dissertation project exploring Russian real estate price dynamics. It includes datasets, reproducible analysis notebooks, modelling code, and figures used in the dissertation.

Summary
A reproducible project that analyses trends and drivers of residential real estate prices in Russia. The notebooks walk through data cleaning, exploratory analysis, feature engineering, and model building for short-term price forecasting and interpretation.

Key results
- Identifies the strongest predictors (location, property size, building type, and floor) and demonstrates their effect on price.
- Provides reproducible model pipelines and visualisations used in the dissertation; see notebooks/ for full results and plots.

📚 Contents
- data/: raw and processed datasets (sensitive/raw files excluded from the repo where appropriate)
- notebooks/: analysis notebooks and figure-generation scripts
- src/: scripts, utilities, and model code

⚙️ Reproducibility
1. Create a virtual environment: python3 -m venv .venv && source .venv/bin/activate
2. Install dependencies: pip install -r requirements.txt
3. Run notebooks locally: jupyter lab or open notebooks/ in your preferred environment

Demo
A quick visual summary is shown above; see notebooks/figures or the rendered report for full figures and tables.

Contributing
Suggestions and improvements welcome. Open issues or PRs; cite the dataset source when adding data.

📄 License
This project is released under the MIT License. See LICENSE for details.
