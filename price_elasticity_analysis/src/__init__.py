"""
Price Elasticity Analysis Package

Modular Python library for calculating and analyzing price elasticity of demand.
Includes data loading, cleaning, statistical analysis, and visualization tools.
"""

__version__ = "1.0.0"
__author__ = "Aun Zaidi"
__license__ = "MIT"

from . import data_loading
from . import data_cleaning
from . import elasticity_analysis
from . import visualization

__all__ = [
    'data_loading',
    'data_cleaning',
    'elasticity_analysis',
    'visualization'
]
