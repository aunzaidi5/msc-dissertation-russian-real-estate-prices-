# Contributing to Price Elasticity Analysis

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## 🤝 How to Contribute

### Reporting Issues
1. Check existing issues before creating a new one
2. Provide clear, descriptive titles and descriptions
3. Include steps to reproduce bugs
4. Share relevant output, error messages, or visualizations

### Submitting Changes
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes
4. Add or update tests as needed
5. Update documentation if relevant
6. Commit with clear messages
7. Push to your fork and submit a pull request

## 📐 Code Style

### Python Guidelines
- Follow PEP 8 standards
- Use meaningful variable names
- Add docstrings to all functions (NumPy style)
- Comment complex logic
- Keep functions focused and modular

### Example Function Structure
```python
def calculate_elasticity(df: pd.DataFrame, agg_level: str = 'product') -> pd.DataFrame:
    """
    Calculate price elasticity of demand for products.
    
    Parameters
    ----------
    df : pd.DataFrame
        Cleaned transaction data with columns: StockCode, Quantity, UnitPrice
    agg_level : str
        Aggregation level ('product' groups by StockCode)
    
    Returns
    -------
    pd.DataFrame
        Dataframe with elasticity calculated for each product
    """
    # Implementation
    pass
```

## ✅ Testing

- Write tests for new features
- Ensure existing tests pass before submitting PR
- Aim for >80% code coverage for new code
- Test edge cases (empty data, nulls, outliers)

```bash
pytest tests/
```

## 📝 Documentation

- Update README.md for user-facing changes
- Add docstrings to new functions
- Include examples for new features
- Document any new dependencies

## 🔍 Pull Request Process

1. **Title**: Clear, descriptive (e.g., "Add cross-elasticity analysis")
2. **Description**: What changes, why, and how to test
3. **Checklist**:
   - [ ] Tests pass
   - [ ] Documentation updated
   - [ ] Code follows style guidelines
   - [ ] Commits have clear messages

## 💡 Feature Ideas

- **Time-Series Analysis**: Model elasticity trends over time
- **Cross-Elasticity**: Analyze substitute/complement products
- **Segmentation**: Customer or category-specific elasticity
- **Predictions**: ML model to forecast elasticity
- **Interactive Dashboard**: Streamlit/Dash interface
- **A/B Testing**: Statistical framework for price experiments

## 🏗️ Architecture Decisions

The project uses a modular structure:
- **data_loading.py**: Data input and validation
- **data_cleaning.py**: Data quality and preparation
- **elasticity_analysis.py**: Core analysis logic
- **visualization.py**: Output generation
- **main.py**: Pipeline orchestration

New features should follow this pattern and be placed in the appropriate module.

## 📚 Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/price_elasticity_analysis.git
cd price_elasticity_analysis

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install with dev dependencies
pip install -r requirements.txt
pip install pytest pytest-cov black flake8

# Create feature branch
git checkout -b feature/your-feature
```

## 🚀 Release Process

Maintainers follow semantic versioning (MAJOR.MINOR.PATCH):
- MAJOR: Breaking changes
- MINOR: New features
- PATCH: Bug fixes

## ❓ Questions?

- Check existing documentation and notebooks
- Review similar implementations in the codebase
- Open a discussion issue for major changes

Thank you for contributing! 🎉
